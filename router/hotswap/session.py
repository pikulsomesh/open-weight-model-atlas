"""Session memory that lives outside every model (atlas-session/0.1, docs/hotswap_contract.md §2).

A model loaded cold for turn N has never seen turns 1..N-1. What it gets is a *handoff packet*
compiled from this store. Strategies (docs/hotswap_design.md §3.4):

  none    the current instruction only
  last    + the previous user and assistant turns
  full    + the whole transcript, oldest dropped first to fit
  packet  pinned facts -> rolling digest of older turns -> relevant artifact cards ->
          last k turns verbatim -> retrieved older turns, trimmed to the model's budget
"""
from __future__ import annotations

import json
import re
import time
import uuid
from collections.abc import Callable
from dataclasses import asdict, dataclass, field
from pathlib import Path

SCHEMA = "atlas-session/0.1"
STRATEGIES = ("none", "last", "full", "packet")


def n_tokens(text: str) -> int:
    """Token estimate (4 characters per token); good enough for budgeting a packet."""
    return max(1, len(text) // 4)


@dataclass
class Artifact:
    id: str
    kind: str                         # text | image | audio | video
    ref: str                          # path relative to the session dir, or a URL
    surrogate_text: str = ""          # caption, transcript, or the prompt that made it
    produced_by: dict | None = None   # {"model": key, "step": step id}; None = user upload
    spec: str | None = None           # the prompt/instruction that produced it


@dataclass
class Turn:
    id: str
    role: str                         # user | assistant
    text: str = ""
    route: str | None = None
    model: str | None = None
    step: str | None = None
    artifacts: list[Artifact] = field(default_factory=list)
    plan: list[dict] | None = None
    t: float = field(default_factory=time.time)


@dataclass
class Session:
    session_id: str
    turns: list[Turn] = field(default_factory=list)
    pinned_facts: list[str] = field(default_factory=list)
    summary: str = ""
    schema: str = SCHEMA

    # ---------------------------------------------------------------- mutation
    def add_turn(self, role: str, text: str = "", **kw) -> Turn:
        t = Turn(id=f"t{len(self.turns) + 1}", role=role, text=text, **kw)
        self.turns.append(t)
        return t

    def new_artifact_id(self) -> str:
        return f"a{sum(len(t.artifacts) for t in self.turns) + 1}"

    def pin(self, facts: list[str]) -> None:
        for f in facts:
            f = f.strip()
            if f and f.lower() not in {x.lower() for x in self.pinned_facts}:
                self.pinned_facts.append(f)

    # ---------------------------------------------------------------- lookup
    def artifacts(self) -> list[Artifact]:
        return [a for t in self.turns for a in t.artifacts]

    def artifact(self, aid: str) -> Artifact | None:
        return next((a for a in self.artifacts() if a.id == aid), None)

    def latest(self, kind: str) -> Artifact | None:
        for t in reversed(self.turns):
            for a in reversed(t.artifacts):
                if a.kind == kind:
                    return a
        return None

    def last_assistant_text(self) -> str:
        for t in reversed(self.turns):
            if t.role == "assistant" and t.text:
                return t.text
        return ""

    # ---------------------------------------------------------------- io
    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, d: dict) -> Session:
        turns = [Turn(**{**t, "artifacts": [Artifact(**a) for a in t.get("artifacts", [])]})
                 for t in d.get("turns", [])]
        return cls(session_id=d["session_id"], turns=turns, pinned_facts=list(d.get("pinned_facts", [])),
                   summary=d.get("summary", ""), schema=d.get("schema", SCHEMA))


class SessionStore:
    """sessions/<id>/session.json + sessions/<id>/artifacts/."""

    def __init__(self, root: str | Path):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)
        self._cache: dict[str, Session] = {}

    def dir(self, sid: str) -> Path:
        if not re.fullmatch(r"[A-Za-z0-9_.-]{1,80}", sid):
            raise ValueError(f"bad session id {sid!r}")
        d = self.root / sid
        (d / "artifacts").mkdir(parents=True, exist_ok=True)
        return d

    def new(self, sid: str | None = None) -> Session:
        sid = sid or "s_" + time.strftime("%Y%m%d") + "_" + uuid.uuid4().hex[:6]
        s = Session(sid)
        self._cache[sid] = s
        self.save(s)
        return s

    def get(self, sid: str) -> Session:
        if sid not in self._cache:
            p = self.dir(sid) / "session.json"
            self._cache[sid] = Session.from_dict(json.loads(p.read_text())) if p.exists() else Session(sid)
        return self._cache[sid]

    def put(self, d: dict) -> Session:
        s = Session.from_dict(d)
        self._cache[s.session_id] = s
        self.save(s)
        return s

    def save(self, s: Session) -> None:
        p = self.dir(s.session_id) / "session.json"
        tmp = p.with_suffix(".tmp")
        tmp.write_text(json.dumps(s.to_dict(), indent=1))
        tmp.replace(p)

    def artifact_path(self, sid: str, name: str) -> Path:
        return self.dir(sid) / "artifacts" / name


# ======================================================================== handoff packet
def _turn_line(t: Turn, limit: int | None = None) -> str:
    who = "User" if t.role == "user" else f"Assistant ({t.route or 'answer'})"
    txt = t.text if limit is None or len(t.text) <= limit else t.text[:limit].rsplit(" ", 1)[0] + " ..."
    bits = [f"{who}: {txt}".rstrip()]
    for a in t.artifacts:
        bits.append(f"  [{a.kind} {a.id}: {a.surrogate_text[:200]}]")
    return "\n".join(bits)


def artifact_card(a: Artifact) -> str:
    src = "uploaded by the user" if not a.produced_by else f"made by {a.produced_by.get('model')}"
    return f"- {a.id} ({a.kind}, {src}): {a.surrogate_text or a.spec or ''}".strip()


def digest(turns: list[Turn], per_turn: int = 160) -> str:
    """Extractive rolling summary of older turns: one short line each (no model call)."""
    return "\n".join(_turn_line(t, per_turn).split("\n")[0] for t in turns)


@dataclass
class Packet:
    system: str
    context: str                      # everything the model is told about the session
    instruction: str
    parts: dict[str, int]             # tokens per part (for "what the model saw")
    strategy: str

    def messages(self) -> list[dict]:
        user = (self.context + "\n\n" if self.context else "") + self.instruction
        return [{"role": "system", "content": self.system}, {"role": "user", "content": user}]

    def text(self) -> str:
        return (self.context + "\n\n" if self.context else "") + self.instruction


def build_packet(s: Session, instruction: str, strategy: str = "packet", budget_tokens: int = 3000,
                 system: str = "You are a helpful assistant.", k_last: int = 4,
                 embed: Callable[[list[str]], list[list[float]]] | None = None,
                 exclude_current: bool = True) -> Packet:
    """Compile the context a freshly loaded model receives.

    exclude_current: the newest user turn is the one being answered; its text is already in
    `instruction`, so it is left out of the history.
    """
    if strategy not in STRATEGIES:
        raise ValueError(strategy)
    hist = list(s.turns)
    if exclude_current and hist and hist[-1].role == "user":
        hist = hist[:-1]
    budget = budget_tokens - n_tokens(system) - n_tokens(instruction)
    parts: dict[str, str] = {}

    if strategy == "none" or not hist:
        pass
    elif strategy == "last":
        last = hist[-2:]
        parts["recent"] = "Previous exchange:\n" + "\n".join(_turn_line(t) for t in last)
    elif strategy == "full":
        lines = [_turn_line(t) for t in hist]
        while lines and n_tokens("\n".join(lines)) > budget - 10:
            lines.pop(0)                                   # oldest first
        if lines:
            parts["transcript"] = "Conversation so far:\n" + "\n".join(lines)
    else:  # packet
        recent, older = hist[-k_last:], hist[:-k_last]
        if s.pinned_facts:
            parts["facts"] = "Facts and constraints from this session (keep them):\n" + \
                "\n".join(f"- {f}" for f in s.pinned_facts)
        if older:
            parts["summary"] = "Earlier in this session:\n" + (s.summary or digest(older))
        arts = s.artifacts()
        if arts:
            parts["artifacts"] = "Files in this session:\n" + "\n".join(artifact_card(a) for a in arts[-6:])
        parts["recent"] = "Most recent turns:\n" + "\n".join(_turn_line(t) for t in recent)
        if older and embed is not None:
            vecs = embed([instruction] + [t.text for t in older])
            q = vecs[0]
            scored = sorted(((sum(a * b for a, b in zip(q, v)), t) for v, t in zip(vecs[1:], older)),
                            key=lambda x: -x[0])
            parts["retrieved"] = "Possibly relevant earlier turns:\n" + \
                "\n".join(_turn_line(t, 400) for _, t in scored[:2])
        # trim bottom-up by priority: retrieved, summary, artifacts, recent (oldest line first), facts
        for key in ("retrieved", "summary", "artifacts"):
            if sum(n_tokens(v) for v in parts.values()) <= budget:
                break
            parts.pop(key, None)
        while "recent" in parts and sum(n_tokens(v) for v in parts.values()) > budget:
            lines = parts["recent"].split("\n")
            if len(lines) <= 2:
                parts.pop("recent")
                break
            parts["recent"] = "\n".join([lines[0]] + lines[2:])
        order = ["facts", "summary", "artifacts", "recent", "retrieved"]
        parts = {k: parts[k] for k in order if k in parts}

    ctx = "\n\n".join(parts.values())
    return Packet(system=system, context=ctx, instruction=instruction,
                  parts={k: n_tokens(v) for k, v in parts.items()}, strategy=strategy)
