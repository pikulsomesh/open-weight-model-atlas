"""Router decisions: which sub-area a prompt belongs to, and how hard it is.

Backends:
  julia    SupersonicLabs/Julia-1 (144M encoder, Apache-2.0): typed decisions
           (state + question + 2-20 options -> probabilities). Not a generative model.
  keyword  regex baseline, no model. Used when Julia-1 is not installed and as the
           baseline the router model has to beat.

Modes:
  hierarchical  call 1 picks the area, call 2 picks the sub-area inside it (+ difficulty).
  flat          one call over every routable sub-area (works while there are <= 20).
"""
from __future__ import annotations

import os
import re
import time
from dataclasses import dataclass

from .tree import Area

MAX_STATE_CHARS = 4000   # Julia-1 historical benchmarks used 1,024 tokens; keep inputs short.
# Request-centric option texts (what a user asking for this would want). The taxonomy
# definitions describe models, not requests; Julia-1 scores a request against the option
# text, so wording matters (its card: "Keep the options clear and distinct").
REQUEST_TEXT = {
    "text.chat": "Conversation, advice, explanations, writing, rewriting or translating text",
    "text.reasoning": "A math, physics, chemistry or logic problem that needs step-by-step calculation",
    "text.coding": "Writing, explaining, converting or debugging program code, scripts or SQL",
    "text.summarization": "Summarizing or condensing a given text into its key points",
    "speech.asr": "Turning an audio recording into written text (transcription, subtitles)",
    "speech.tts": "Producing spoken audio that reads a given text aloud",
    "speech.s2s": "A live spoken conversation or speech-to-speech translation",
    "speech.voice_cloning": "Speaking new words in the voice from a provided sample recording",
    "vision.vqa": "Answering a question about what is shown in a photo or image",
    "vision.reasoning": "Solving a problem shown in a diagram, chart or figure image",
    "vision.ocr_document": "Reading text, tables or numbers from a scanned document, receipt or screenshot",
    "vision.classification_detection": "Labelling what objects are in an image or drawing boxes around them",
    "vision.segmentation": "Cutting out or masking objects in an image pixel by pixel",
    "video.understanding": "Answering a question about what happens in a video clip",
    "audio.music_gen": "Composing music or sound effects from a description",
    "audio.understanding": "Identifying or describing non-speech sounds or music in an audio clip",
    "imagegen.t2i": "Creating a new picture, drawing, logo or illustration from a description",
    "imagegen.editing": "Editing or retouching an existing photo or image",
    "retrieval.embeddings": "Turning many texts into vectors for semantic search, clustering or similarity",
    "retrieval.reranking": "Ordering a list of search results or passages by relevance to a query",
}
# Same options with two short example requests each. Examples are written separately from
# bench/router/prompts.jsonl (no overlap) so the hand-written set stays a fair test.
EXAMPLES = {
    "text.chat": ["what should I cook tonight", "write a thank-you note to my neighbour"],
    "text.reasoning": ["a car travels 150 km in 2.5 hours, what is its average speed", "solve x^2 - 5x + 6 = 0"],
    "text.coding": ["fix this TypeError in my Python script", "write a function that merges two sorted arrays"],
    "text.summarization": ["summarize this report in five bullets", "give me a one-paragraph summary of the text below"],
    "speech.asr": ["transcribe this interview audio", "turn this voice message into text"],
    "speech.tts": ["read my essay out loud as an mp3", "make an audio version of this text"],
    "speech.s2s": ["let's talk by voice", "interpret my spoken Spanish into spoken English"],
    "speech.voice_cloning": ["make my recorded voice say this new line", "narrate this in the voice from the sample clip"],
    "vision.vqa": ["what animal is in this picture", "how many cars are in the photo"],
    "vision.reasoning": ["what is the area of the triangle in this figure", "which line in the plot grows fastest"],
    "vision.ocr_document": ["pull the invoice number from this scan", "what does the sign in the photo say"],
    "vision.classification_detection": ["find all the cars in this photo", "what objects are in this image"],
    "vision.segmentation": ["cut out the person from this photo", "mask the road in this image"],
    "video.understanding": ["what happens in this video", "summarize this clip"],
    "audio.music_gen": ["make a lo-fi beat", "compose a short piano tune"],
    "audio.understanding": ["what instrument is playing", "what is this sound"],
    "imagegen.t2i": ["make a picture of a castle on a hill", "design an icon of a rocket"],
    "imagegen.editing": ["blur the background of my photo", "make this picture black and white"],
    "retrieval.embeddings": ["index my documents for semantic search", "group these sentences by meaning"],
    "retrieval.reranking": ["sort these retrieved passages by relevance", "rank the results for my query"],
}

AREA_TEXT = {
    "text": "Only text in and text out: chat, writing, math, code or summaries",
    "speech": "Spoken audio: transcribing recordings, reading text aloud, voice conversation",
    "vision": "Understanding a provided image, photo, chart or scanned document",
    "image_generation": "Creating or editing pictures",
    "video": "Understanding a provided video clip",
    "audio": "Music or non-speech sounds: generating or recognising them",
    "retrieval": "Search infrastructure: embedding many texts or reranking search results",
}

DIFFICULTY_RUBRIC = [
    "Trivial: small talk, a lookup, or a one-step answer",
    "Moderate: a few reasoning steps or a short piece of work",
    "Hard: many steps, careful reasoning, or expert knowledge",
]


@dataclass
class Decision:
    area: str
    sub_area: str
    confidence: float
    difficulty: int | None
    backend: str
    mode: str
    latency_ms: float
    probabilities: dict


class KeywordRouter:
    name = "keyword"
    RULES = [
        ("text.coding", r"\b(def |class |function|python|javascript|code|bug|compile|regex|sql|api)\b|```"),
        ("text.reasoning", r"\b(solve|prove|how many|how much|calculate|equation|probability|percent|\d+\s*%|\d+\s*[-+*/x]\s*\d+)"),
        ("text.summarization", r"\b(summar|tl;?dr|condense|key points|shorten)"),
        ("speech.asr", r"\b(transcribe|transcript|audio file|recording)\b"),
        ("speech.tts", r"\b(read (this|it) aloud|text to speech|tts|voice over)\b"),
        ("imagegen.t2i", r"\b(draw|generate an? (image|picture|logo|illustration)|render a)\b"),
        ("vision.vqa", r"\b(in this (image|photo|picture)|what is in the (image|photo))\b"),
        ("retrieval.embeddings", r"\b(embed|vector|semantic search|similarity)\b"),
    ]

    def __init__(self, tree: dict[str, Area]):
        self.tree = tree

    def decide(self, prompt: str, mode: str = "flat", area: str | None = None) -> Decision:
        t0 = time.perf_counter()
        allowed = set(self.tree[area].sub_areas) if area else None
        sub = next(iter(allowed)) if allowed and "text.chat" not in allowed else "text.chat"
        for sid, pat in self.RULES:
            if allowed and sid not in allowed:
                continue
            if re.search(pat, prompt, re.I):
                sub = sid
                break
        area = sub.split(".")[0]
        area = {"imagegen": "image_generation"}.get(area, area)
        return Decision(area, sub, 1.0, None, self.name, mode, (time.perf_counter() - t0) * 1e3, {})


class EmbedRouter:
    """Zero-shot nearest-description router with a small sentence-embedding model
    (the pattern used by semantic-router style libraries). Baseline for Julia-1."""
    name = "embed"

    def __init__(self, tree: dict[str, Area], model: str = "sentence-transformers/all-MiniLM-L6-v2"):
        from sentence_transformers import SentenceTransformer

        self.tree = tree
        t0 = time.perf_counter()
        self.model = SentenceTransformer(model, device="cpu")
        self.load_s = time.perf_counter() - t0
        self.ids = [s.id for a in tree.values() for s in a.sub_areas.values()]
        self.mat = self.model.encode([REQUEST_TEXT.get(i, i) for i in self.ids], normalize_embeddings=True)

    def decide(self, prompt: str, mode: str = "flat", area: str | None = None) -> Decision:
        t0 = time.perf_counter()
        v = self.model.encode([prompt[:MAX_STATE_CHARS]], normalize_embeddings=True)[0]
        sims = self.mat @ v
        if area:
            sims = sims.copy()
            for j, sid in enumerate(self.ids):
                if sid not in self.tree[area].sub_areas:
                    sims[j] = -1e9
        i = int(sims.argmax())
        sub = self.ids[i]
        area = next(a.id for a in self.tree.values() if sub in a.sub_areas)
        return Decision(area, sub, float(sims[i]), None, self.name, mode, (time.perf_counter() - t0) * 1e3,
                        {"task": dict(zip(self.ids, map(float, sims)))})


class TrainedEmbedRouter:
    """Supervised router: logistic regression on sentence embeddings of labeled example
    requests. Covers only the sub-areas it has training data for (falls back to the first
    sub-area of the given area otherwise)."""
    name = "embed-trained"

    def __init__(self, tree: dict[str, Area], texts: list[str], labels: list[str],
                 model: str = "sentence-transformers/all-MiniLM-L6-v2"):
        from sentence_transformers import SentenceTransformer
        from sklearn.linear_model import LogisticRegression

        self.tree = tree
        t0 = time.perf_counter()
        self.model = SentenceTransformer(model, device="cpu")
        x = self.model.encode([t[:MAX_STATE_CHARS] for t in texts], normalize_embeddings=True, batch_size=64)
        self.clf = LogisticRegression(max_iter=2000, C=4.0).fit(x, labels)
        self.load_s = time.perf_counter() - t0
        self.n_train = len(texts)

    def decide(self, prompt: str, mode: str = "flat", area: str | None = None) -> Decision:
        t0 = time.perf_counter()
        v = self.model.encode([prompt[:MAX_STATE_CHARS]], normalize_embeddings=True)
        p = self.clf.predict_proba(v)[0]
        probs = dict(zip(self.clf.classes_, map(float, p)))
        allowed = {k: v for k, v in probs.items() if not area or k in self.tree[area].sub_areas}
        if allowed:
            sub = max(allowed, key=allowed.get)
        else:
            sub = next(iter(self.tree[area].sub_areas))
        a = next(x.id for x in self.tree.values() if sub in x.sub_areas)
        return Decision(a, sub, probs.get(sub, 0.0), None, self.name, mode, (time.perf_counter() - t0) * 1e3,
                        {"task": probs})


class LlmRouter:
    """A small generative LLM as router: llama.cpp with a grammar that only allows one label.
    Kept resident (it is the always-on component), so only the decision cost is per request."""
    name = "llm"

    def __init__(self, tree: dict[str, Area], model_path, threads: int | None = None):
        from .serve import LlamaServer

        self.tree = tree
        self.ids = [s.id for a in tree.values() for s in a.sub_areas.values()]
        self.srv = LlamaServer(model_path, ctx=4096, threads=threads)
        self.load_s = self.srv.start()

    def decide(self, prompt: str, mode: str = "flat", area: str | None = None) -> Decision:
        import requests

        t0 = time.perf_counter()
        ids = [i for i in self.ids if not area or i in self.tree[area].sub_areas]
        menu = "\n".join(f"{i}: {REQUEST_TEXT.get(i, i)}" for i in ids)
        grammar = "root ::= " + " | ".join(f'"{i}"' for i in ids)
        msg = (f"Classify the user request into exactly one category.\n\nCategories:\n{menu}\n\n"
               f"User request:\n\"\"\"\n{prompt[:1500]}\n\"\"\"\n\nCategory:")
        r = requests.post(self.srv.url + "/v1/chat/completions", timeout=600, json={
            "messages": [{"role": "user", "content": msg}], "max_tokens": 16, "temperature": 0,
            "grammar": grammar}).json()
        sub = r["choices"][0]["message"]["content"].strip()
        if sub not in ids:
            sub = ids[0]
        a = next(x.id for x in self.tree.values() if sub in x.sub_areas)
        return Decision(a, sub, 1.0, None, self.name, mode, (time.perf_counter() - t0) * 1e3, {})

    def close(self):
        self.srv.stop()


class JuliaRouter:
    name = "julia"

    def __init__(self, tree: dict[str, Area], model_dir: str | None = None, threads: int | None = None,
                 style: str = "request", instruction: str = "Which team should handle this request?"):
        if threads:
            os.environ.setdefault("JULIA_CPU_THREADS", str(threads))
        from julia import load_model  # installed from the SupersonicLabs/Julia-1 repo

        self.tree, self.style, self.instruction = tree, style, instruction
        t0 = time.perf_counter()
        self.engine = load_model(model_dir or os.environ.get("JULIA_MODEL_DIR", "Julia-1"),
                                 device="cpu", strict_encoding=True, max_length=8192, head_length=512)
        self.load_s = time.perf_counter() - t0

    def _sub_text(self, s) -> str:
        if self.style == "examples" and s.id in EXAMPLES:
            # Julia-1 caps each option at 48 tokens, so one short example only.
            return f'{REQUEST_TEXT.get(s.id, s.name)}, e.g. "{EXAMPLES[s.id][0]}"'
        return REQUEST_TEXT.get(s.id, s.name) if self.style in ("request", "examples") else f"{s.name}. {s.definition}"

    def _area_text(self, a) -> str:
        return AREA_TEXT.get(a.id, a.description()) if self.style in ("request", "examples") else a.description()

    def _ask(self, prompt: str, questions: dict) -> dict:
        return self.engine.predict(state=prompt[:MAX_STATE_CHARS], questions=questions)["answers"]

    def decide(self, prompt: str, mode: str = "hierarchical", area: str | None = None) -> Decision:
        """area: modality already known from the request (e.g. no attachment -> text). When given,
        only the sub-area question is asked, inside that area."""
        t0 = time.perf_counter()
        difficulty_q = {"type": "score", "instructions": "How difficult is this request to answer well?",
                        "criteria": DIFFICULTY_RUBRIC}
        if mode == "noul":
            # One yes/no question per sub-area, scored independently; take the most likely "yes".
            subs = [s for a in self.tree.values() for s in a.sub_areas.values() if not area or a.id == area]
            qs = {s.id: {"type": "noul", "instructions": f"Is this request asking for: {self._sub_text(s)}?"} for s in subs}
            qs["difficulty"] = difficulty_q
            ans = self._ask(prompt, qs)
            def p_yes(a):
                p = a.get("probability", a.get("probabilities"))
                if isinstance(p, dict):
                    p = p.get("true", p.get(True, max(p.values())))
                return float(p)
            yes = {s.id: p_yes(ans[s.id]) for s in subs}
            sub = max(yes, key=yes.get)
            area = next(a.id for a in self.tree.values() if sub in a.sub_areas)
            probs, conf = {"task": yes}, yes[sub]
        elif mode == "flat" and not area:
            crit = {s.id: self._sub_text(s) for a in self.tree.values() for s in a.sub_areas.values()}
            ans = self._ask(prompt, {
                "task": {"type": "choice", "instructions": self.instruction,
                         "criteria": crit},
                "difficulty": difficulty_q})
            sub = ans["task"]["choice"]
            area = next(a.id for a in self.tree.values() if sub in a.sub_areas)
            probs = {"task": ans["task"]["probabilities"]}
            conf = ans["task"].get("max_probability", max(probs["task"].values()))
        else:
            if area:
                a_ans = {"choice": area, "probabilities": {area: 1.0}}
            else:
                a_ans = self._ask(prompt, {"area": {
                    "type": "choice", "instructions": self.instruction,
                    "criteria": {a.id: self._area_text(a) for a in self.tree.values()}}})["area"]
            area = a_ans["choice"]
            subs = self.tree[area].sub_areas
            questions = {"difficulty": difficulty_q}
            if len(subs) > 1:
                questions["task"] = {"type": "choice", "instructions": self.instruction,
                                     "criteria": {s.id: self._sub_text(s) for s in subs.values()}}
            ans = self._ask(prompt, questions)
            if "task" in ans:
                sub, p_sub = ans["task"]["choice"], ans["task"]["probabilities"]
            else:
                sub, p_sub = next(iter(subs)), {next(iter(subs)): 1.0}
            probs = {"area": a_ans["probabilities"], "task": p_sub}
            conf = max(a_ans["probabilities"].values()) * max(p_sub.values())
        d = ans["difficulty"]
        difficulty = next((d[k] for k in ("score", "index", "choice") if isinstance(d.get(k), int)), None)
        if difficulty is None and d.get("probabilities"):
            p = d["probabilities"]
            vals = list(p.values()) if isinstance(p, dict) else list(p)
            difficulty = max(range(len(vals)), key=vals.__getitem__)
        return Decision(area, sub, float(conf), int(difficulty) if difficulty is not None else None,
                        self.name, mode, (time.perf_counter() - t0) * 1e3, probs)


def make_router(tree: dict[str, Area], backend: str = "auto"):
    if backend in ("auto", "julia"):
        try:
            return JuliaRouter(tree)
        except ImportError:
            if backend == "julia":
                raise
    return KeywordRouter(tree)
