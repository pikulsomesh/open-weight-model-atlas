// Plain-language names for tasks, areas and devices, one source for every page.
// The taxonomy keeps its technical names (config/taxonomy.yaml, config/compute_tiers.yaml);
// apply(meta) swaps in the plain ones for display and keeps the original as `tech`.
// Anything not listed here keeps its own name, so a new task or device still shows.
(function () {
  "use strict";
  const AREAS = {
    text: "Text", speech: "Speech", vision: "Understand images", image_generation: "Create and edit images",
    video: "Video", multimodal: "All-in-one models", retrieval: "Search", audio: "Music and sounds",
  };
  const TASKS = {
    "text.chat": "Chat and writing",
    "text.reasoning": "Math and science problems",
    "text.coding": "Writing code",
    "text.summarization": "Summarizing text",
    "text.long_context": "Very long documents",
    "speech.asr": "Speech to text",
    "speech.tts": "Reading text aloud",
    "speech.s2s": "Spoken conversation",
    "speech.voice_cloning": "Copying a voice",
    "vision.vqa": "Questions about a picture",
    "vision.reasoning": "Math and diagrams in pictures",
    "vision.ocr_document": "Reading scans and documents",
    "vision.classification_detection": "Recognizing and finding objects",
    "vision.segmentation": "Outlining objects",
    "imagegen.t2i": "Creating an image",
    "imagegen.editing": "Editing an image",
    "video.t2v": "Creating a video",
    "video.i2v": "Turning a picture into a video",
    "video.understanding": "Questions about a video",
    "multimodal.generalist": "Text, images and sound in one model",
    "retrieval.embeddings": "Searching by meaning",
    "retrieval.reranking": "Sorting search results",
    "audio.music_gen": "Creating music and sounds",
    "audio.understanding": "Questions about sounds",
  };
  // In the order most visitors look for them. `on` completes "... on <device>".
  const DEVICES = {
    cpu_4c_16g: { name: "Laptop or PC, 16 GB", on: "a laptop or PC with 16 GB of memory" },
    cpu_4c_8g: { name: "Laptop or PC, 8 GB", on: "a laptop or PC with 8 GB of memory" },
    apple_16g: { name: "Mac (M1 or newer), 16 GB", on: "a Mac with 16 GB of memory" },
    apple_8g: { name: "Mac (M1 or newer), 8 GB", on: "a Mac with 8 GB of memory" },
    gpu_8g: { name: "PC with 8 GB graphics card", on: "a PC with an 8 GB graphics card" },
    gpu_16g: { name: "PC with 16 GB graphics card", on: "a PC with a 16 GB graphics card" },
    phone_8g: { name: "Phone, 8 GB", on: "a phone with 8 GB of memory" },
    sbc_8g: { name: "Raspberry Pi or similar, 8 GB", on: "a Raspberry Pi or similar board with 8 GB" },
    sbc_4g: { name: "Raspberry Pi or similar, 4 GB", on: "a Raspberry Pi or similar board with 4 GB" },
    jetson_8g: { name: "Jetson AI board, 8 GB", on: "a Jetson AI board with 8 GB" },
  };
  function apply(meta) {
    if (!meta || meta._plain) return meta;
    const swap = (x, name) => { x.tech = x.name; if (name) x.name = name; };
    for (const a of meta.areas || []) { swap(a, AREAS[a.id]); for (const s of a.sub_areas || []) swap(s, TASKS[s.id]); }
    const order = Object.keys(DEVICES), rank = (t) => (order.indexOf(t.id) < 0 ? 99 : order.indexOf(t.id));
    for (const t of meta.tiers || []) { swap(t, DEVICES[t.id]?.name); t.on = DEVICES[t.id]?.on || t.name; }
    meta.tiers?.sort((a, b) => rank(a) - rank(b));
    meta._plain = true;
    return meta;
  }

  // A speed in everyday words. ~0.75 English words per token (rule of thumb, as in the guide);
  // people read about 238 words a minute, 4 a second (Brysbaert 2019, a review of 190 studies).
  const n = (v) => (v >= 10 ? String(Math.round(v)) : v >= 1 ? String(+v.toFixed(1)) : v.toPrecision(1));
  const time = (s) => (s < 1 ? "under a second" : s < 90 ? `${n(s)} seconds` : s < 5400 ? `${n(s / 60)} minutes` : `${n(s / 3600)} hours`);
  function speed(metric, v) {
    if (v == null || !(v > 0)) return "";
    if (metric === "gen_tok_s") {
      const w = v * 0.75;
      return `about ${w < 1.5 ? (w < 0.95 ? "one word every " + n(1 / w) + " seconds" : "1 word a second") : Math.round(w) + " words a second"}, ${w < 2.5 ? "slower than you read" : w <= 6 ? "about as fast as you read" : "faster than you read"}`;
    }
    if (metric === "rtfx") return `1 minute of audio takes ${time(60 / v)}`;
    if (metric === "rtf") return `1 minute of speech takes ${time(60 * v)}`;
    if (metric === "s_per_image") return `${time(v)} per image`;
    if (metric === "s_per_video") return `${time(v)} per clip`;
    if (metric === "images_s") return v >= 1 ? `${n(v)} images a second` : `${time(1 / v)} per image`;
    if (metric === "texts_s") return `${n(v)} texts a second`;
    if (metric === "pairs_s") return `${n(v)} results checked a second`;
    return "";
  }
  window.ATLAS_LABELS = { apply, speed };
})();
