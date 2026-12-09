// One Web Worker per loaded model. Everything happens on the visitor's device: weights are
// fetched from Hugging Face on first use, cached by the browser, and released when the page
// terminates this worker (which hands its whole WebAssembly heap back, unlike dispose()).
//
// Messages in:  {type:"load", key, model, task, device, dtype, device_map?, extra?}
//               {type:"run", runId, task, input, options} | {type:"stop"}
// Messages out: {type:"ready"|"progress"|"loaded"|"token"|"result"|"error", ...}

const CDN = new URL(self.location.href).searchParams.get("cdn");
const T = await import(CDN);
T.env.allowLocalModels = false;

let entry = null; // {pipe} or {model, processor}
let stopper = null;
let extra = {};
const post = (msg) => self.postMessage(msg);

async function load({ key, model, task, device, dtype, device_map, extra: ex }) {
  extra = ex || {};
  const files = {};
  const t0 = performance.now();
  const progress_callback = (p) => {
    if (p.file && p.total) files[p.file] = p.total;
    if (p.status === "progress") post({ type: "progress", key, file: p.file, fileLoaded: p.loaded, fileTotal: p.total });
  };
  if (task === "image-text-to-text") {
    const processor = await T.AutoProcessor.from_pretrained(model, { progress_callback });
    const m = await T.AutoModelForVision2Seq.from_pretrained(model, { dtype, device, progress_callback });
    entry = { model: m, processor };
  } else if (task === "text-to-image") {
    const processor = await T.AutoProcessor.from_pretrained(model, { progress_callback });
    const m = await T.MultiModalityCausalLM.from_pretrained(model, { dtype, device: device_map || device, progress_callback });
    entry = { model: m, processor };
  } else {
    entry = { pipe: await T.pipeline(task, model, { device, dtype, progress_callback }) };
  }
  const bytes = Object.values(files).reduce((a, b) => a + b, 0);
  post({ type: "loaded", key, loadMs: performance.now() - t0, bytes, files, device, dtype: typeof dtype === "string" ? dtype : "mixed" });
}

function wav(samples, rate) {
  const buf = new ArrayBuffer(44 + samples.length * 2);
  const v = new DataView(buf);
  const w = (o, s) => [...s].forEach((c, i) => v.setUint8(o + i, c.charCodeAt(0)));
  w(0, "RIFF"); v.setUint32(4, 36 + samples.length * 2, true); w(8, "WAVE"); w(12, "fmt ");
  v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true); v.setUint32(24, rate, true);
  v.setUint32(28, rate * 2, true); v.setUint16(32, 2, true); v.setUint16(34, 16, true); w(36, "data");
  v.setUint32(40, samples.length * 2, true);
  for (let i = 0; i < samples.length; i++) v.setInt16(44 + i * 2, Math.max(-1, Math.min(1, samples[i])) * 0x7fff, true);
  return new Blob([buf], { type: "audio/wav" });
}

async function run({ runId, task, input, options }) {
  if (!entry) throw new Error("model not loaded");
  const t0 = performance.now();
  let firstTokenMs = null;
  let nTokens = 0;
  let out;
  const streamerFor = (tokenizer, skipSpecial = true) => new T.TextStreamer(tokenizer, {
    skip_prompt: true, skip_special_tokens: skipSpecial,
    callback_function: (text) => post({ type: "token", runId, text }),
    token_callback_function: () => { nTokens++; if (firstTokenMs === null) firstTokenMs = performance.now() - t0; },
  });

  if (task === "text-generation" || task === "summarization") {
    const { pipe } = entry;
    stopper = new T.InterruptableStoppingCriteria();
    const gen = { max_new_tokens: options.max_new_tokens ?? 256, do_sample: false, streamer: streamerFor(pipe.tokenizer), stopping_criteria: stopper };
    if (task === "text-generation") {
      const res = await pipe(input.messages, gen);
      const last = res[0].generated_text;
      out = Array.isArray(last) ? last.at(-1).content : String(last);
    } else {
      out = (await pipe(input.text, gen))[0].summary_text;
    }
    stopper = null;
  } else if (task === "feature-extraction") {
    const v = (await entry.pipe(input.sentences, { pooling: "mean", normalize: true })).tolist();
    out = input.raw ? { vectors: v } : { sentences: input.sentences, sims: v.map((a) => v.map((b) => a.reduce((s, x, i) => s + x * b[i], 0))) };
  } else if (task === "automatic-speech-recognition") {
    out = (await entry.pipe(input.audio, { chunk_length_s: 30, stride_length_s: 5 })).text;
  } else if (task === "image-classification") {
    out = await entry.pipe(await T.RawImage.fromBlob(input.image), { top_k: 5 });
  } else if (task === "image-text-to-text") {
    const { model, processor } = entry;
    const image = await T.RawImage.fromBlob(input.image);
    const messages = [{ role: "user", content: [{ type: "image" }, { type: "text", text: input.question || "Describe this image." }] }];
    const text = processor.apply_chat_template(messages, { add_generation_prompt: true });
    const inputs = await processor(text, [image], { do_image_splitting: false });
    stopper = new T.InterruptableStoppingCriteria();
    const ids = await model.generate({ ...inputs, max_new_tokens: options.max_new_tokens ?? 200, do_sample: false, streamer: streamerFor(processor.tokenizer), stopping_criteria: stopper });
    out = processor.batch_decode(ids.slice(null, [inputs.input_ids.dims.at(-1), null]), { skip_special_tokens: true })[0].trim();
    stopper = null;
  } else if (task === "text-to-speech") {
    const o = {};
    if (extra.speaker_embeddings) o.speaker_embeddings = extra.speaker_embeddings;
    const res = await entry.pipe(input.text, o);
    out = { audio: wav(res.audio, res.sampling_rate), seconds: res.audio.length / res.sampling_rate };
  } else if (task === "text-to-image") {
    const { model, processor } = entry;
    const inputs = await processor([{ role: "<|User|>", content: input.prompt }], { chat_template: "text_to_image" });
    const n = processor.num_image_tokens;
    const images = await model.generate_images({ ...inputs, min_new_tokens: n, max_new_tokens: n, do_sample: true });
    nTokens = n;
    out = { image: await images[0].toBlob() };
  } else {
    throw new Error("unsupported task " + task);
  }

  const totalMs = performance.now() - t0;
  const decodeMs = firstTokenMs === null ? null : totalMs - firstTokenMs;
  post({ type: "result", runId, out, totalMs, firstTokenMs, nTokens, tokPerSec: nTokens > 1 && decodeMs > 0 ? (nTokens - 1) / (decodeMs / 1000) : null });
}

self.onmessage = async (e) => {
  const msg = e.data;
  try {
    if (msg.type === "load") await load(msg);
    else if (msg.type === "run") await run(msg);
    else if (msg.type === "stop") stopper?.interrupt();
  } catch (err) {
    post({ type: "error", key: msg.key, runId: msg.runId, op: msg.type, message: String(err?.message ?? err) });
  }
};

post({ type: "ready", version: T.env.version });
