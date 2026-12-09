// Stand-in for transformers.js used by the offline UI test (no network).
export const env = { version: "mock" };
export class InterruptableStoppingCriteria { interrupt() {} }
export class TextStreamer { constructor(tok, o) { this.o = o; } }
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const tinyPng = () => new Blob([new Uint8Array([137, 80, 78, 71, 13, 10, 26, 10])], { type: "image/png" });
export const RawImage = { fromBlob: async () => ({ size: [1, 1] }) };
const progress = async (opts) => {
  opts?.progress_callback?.({ status: "progress", file: "onnx/model.onnx", loaded: 1e8, total: 2e8 });
  await sleep(20);
  opts?.progress_callback?.({ status: "done", file: "onnx/model.onnx", total: 2e8 });
};
async function stream(gen, words) {
  for (const w of words) { gen.streamer.o.token_callback_function?.([1n]); gen.streamer.o.callback_function(w + " "); await sleep(5); }
}
export const AutoProcessor = {
  from_pretrained: async () => ({
    tokenizer: {}, num_image_tokens: 4,
    apply_chat_template: () => "prompt",
    batch_decode: () => ["a mock photo of a dog on a beach"],
  }),
};
const fakeProcessorCall = async () => ({ input_ids: { dims: [1, 3] } });
export const AutoModelForVision2Seq = {
  from_pretrained: async (id, opts) => { await progress(opts); return { generate: async (o) => { await stream(o, ["a", "mock", "photo"]); return { slice: () => ({}) }; } }; },
};
export const MultiModalityCausalLM = {
  from_pretrained: async (id, opts) => { await progress(opts); return { generate_images: async () => [{ toBlob: async () => tinyPng() }] }; },
};
// The demo calls processor(...) as a function: make the processor object callable.
const _ap = AutoProcessor.from_pretrained;
AutoProcessor.from_pretrained = async (...a) => Object.assign(fakeProcessorCall, await _ap(...a));

export async function pipeline(task, model, opts) {
  await progress(opts);
  const fn = async (input, gen) => {
    if (task === "text-generation" || task === "summarization") {
      const words = (task === "summarization" ? "short summary" : `answer from ${model}`).split(" ");
      await stream(gen, words);
      return task === "summarization" ? [{ summary_text: words.join(" ") }] : [{ generated_text: [...input, { role: "assistant", content: words.join(" ") }] }];
    }
    if (task === "feature-extraction") {
      const v = input.map((s, i) => { const a = new Array(8).fill(0); a[(s.length + i) % 8] = 1; return a; });
      return { tolist: () => v };
    }
    if (task === "automatic-speech-recognition") return { text: "hello world" };
    if (task === "image-classification") return [{ label: "tabby cat", score: 0.9 }];
    if (task === "text-to-speech") return { audio: new Float32Array(1600), sampling_rate: 16000 };
  };
  fn.tokenizer = {};
  fn.dispose = async () => {};
  return fn;
}
