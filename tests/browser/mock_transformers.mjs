// Stand-in for transformers.js used by the offline UI test (no network).
export const env = { version: "mock" };
export class InterruptableStoppingCriteria { interrupt() {} }
export class TextStreamer { constructor(tok, o) { this.o = o; } }
export const RawImage = { fromBlob: async () => ({}) };
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
export async function pipeline(task, model, opts) {
  opts.progress_callback?.({ status: "progress", file: "onnx/model.onnx", loaded: 1e8, total: 2e8 });
  await sleep(20);
  opts.progress_callback?.({ status: "done", file: "onnx/model.onnx", total: 2e8 });
  const fn = async (input, gen) => {
    if (task === "text-generation" || task === "summarization") {
      const words = (task === "summarization" ? "short summary" : `answer from ${model}`).split(" ");
      for (const w of words) { gen.streamer.o.token_callback_function?.([1n]); gen.streamer.o.callback_function(w + " "); await sleep(5); }
      return task === "summarization" ? [{ summary_text: words.join(" ") }] : [{ generated_text: [...input, { role: "assistant", content: words.join(" ") }] }];
    }
    if (task === "feature-extraction") {
      const v = input.map((s, i) => { const a = new Array(8).fill(0); a[(s.length + i) % 8] = 1; return a; });
      return { tolist: () => v };
    }
    if (task === "automatic-speech-recognition") return { text: "hello world" };
    if (task === "image-classification") return [{ label: "tabby cat", score: 0.9 }];
  };
  fn.tokenizer = {};
  fn.dispose = async () => {};
  return fn;
}
