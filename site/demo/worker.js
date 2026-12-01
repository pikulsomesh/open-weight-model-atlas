// Runs models off the main thread. Everything happens on the visitor's device:
// weights are fetched from Hugging Face on first use, cached by the browser,
// and released with dispose() when the page unloads a model.
//
// Messages in:  {type:"load", key, model, device, dtype}
//               {type:"run", key, runId, task, input, options}
//               {type:"stop"} | {type:"unload", key}
// Messages out: {type:"progress"|"loaded"|"token"|"result"|"error"|"unloaded", ...}

const CDN = new URL(self.location.href).searchParams.get("cdn");
const T = await import(CDN);
T.env.allowLocalModels = false;

const pipes = new Map(); // key -> {pipe, task}
let stopper = null;

function post(msg) { self.postMessage(msg); }

async function load({ key, model, task, device, dtype }) {
  const files = {}; // file -> bytes
  const t0 = performance.now();
  const opts = {
    device,
    dtype,
    progress_callback: (p) => {
      if (p.file && p.total) files[p.file] = p.total;
      if (p.status === "progress") {
        const loaded = Object.values(files).reduce((a, b) => a + b, 0);
        post({ type: "progress", key, file: p.file, fileLoaded: p.loaded, fileTotal: p.total, totalKnown: loaded });
      }
    },
  };
  const pipe = await T.pipeline(task, model, opts);
  pipes.set(key, { pipe, task });
  const bytes = Object.values(files).reduce((a, b) => a + b, 0);
  post({ type: "loaded", key, loadMs: performance.now() - t0, bytes, files, device, dtype });
}

async function run({ key, runId, task, input, options }) {
  const entry = pipes.get(key);
  if (!entry) throw new Error("model not loaded");
  const { pipe } = entry;
  const t0 = performance.now();
  let firstTokenMs = null;
  let nTokens = 0;
  let out;

  if (task === "text-generation" || task === "summarization") {
    stopper = new T.InterruptableStoppingCriteria();
    const streamer = new T.TextStreamer(pipe.tokenizer, {
      skip_prompt: true,
      skip_special_tokens: task !== "text-generation" || !options.keepSpecial,
      callback_function: (text) => post({ type: "token", runId, text }),
      token_callback_function: () => {
        nTokens++;
        if (firstTokenMs === null) firstTokenMs = performance.now() - t0;
      },
    });
    const gen = {
      max_new_tokens: options.max_new_tokens ?? 256,
      do_sample: false,
      streamer,
      stopping_criteria: stopper,
    };
    if (task === "text-generation") {
      const res = await pipe(input.messages, gen);
      const last = res[0].generated_text;
      out = Array.isArray(last) ? last.at(-1).content : String(last);
    } else {
      const res = await pipe(input.text, gen);
      out = res[0].summary_text;
    }
    stopper = null;
  } else if (task === "feature-extraction") {
    const emb = await pipe(input.sentences, { pooling: "mean", normalize: true });
    const v = emb.tolist();
    if (input.raw) out = { vectors: v };
    else {
    const sims = v.map((a) => v.map((b) => a.reduce((s, x, i) => s + x * b[i], 0)));
    out = { sentences: input.sentences, sims };
    }
  } else if (task === "automatic-speech-recognition") {
    const res = await pipe(input.audio, { chunk_length_s: 30, stride_length_s: 5 });
    out = res.text;
  } else if (task === "image-classification") {
    const img = await T.RawImage.fromBlob(input.image);
    out = await pipe(img, { top_k: 5 });
  } else {
    throw new Error("unsupported task " + task);
  }

  const totalMs = performance.now() - t0;
  const decodeMs = firstTokenMs === null ? null : totalMs - firstTokenMs;
  post({
    type: "result", runId, key, out, totalMs, firstTokenMs, nTokens,
    tokPerSec: nTokens > 1 && decodeMs > 0 ? (nTokens - 1) / (decodeMs / 1000) : null,
  });
}

async function unload({ key }) {
  const entry = pipes.get(key);
  if (entry) {
    await entry.pipe.dispose();
    pipes.delete(key);
  }
  post({ type: "unloaded", key });
}

self.onmessage = async (e) => {
  const msg = e.data;
  try {
    if (msg.type === "load") await load(msg);
    else if (msg.type === "run") await run(msg);
    else if (msg.type === "unload") await unload(msg);
    else if (msg.type === "stop") stopper?.interrupt();
  } catch (err) {
    post({ type: "error", key: msg.key, runId: msg.runId, op: msg.type, message: String(err?.message ?? err) });
  }
};

post({ type: "ready", version: T.env.version });
