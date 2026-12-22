# Model features: what a model says it can do

`tools/fetch_model_features.py` (workflow `model-features.yml`) reads the Hugging Face entry of
each atlas model that answers in text (`CHAT_TASKS` in the script) and writes `data/features/model_features.json`. The model pages show it under "What it says it can do".

These are **PUBLISHED** claims read from the model's own files. They are not tests: a model can accept a
tool list and still call tools badly.

| Feature | Stated when | Not stated |
|---|---|---|
| Tool calling | the chat template's code uses a `tools` list, from the caller or inside a message, or the repo has a tag such as `function-calling` | no chat template, or one that only handles tool calls and results: `null`; a template with nothing about tools: `false` |
| Thinking mode | the template has a setting such as `enable_thinking` ("switch"), or handles `<think>` blocks ("yes") | `null` |
| Structured output | the template uses `response_format` or `json_schema`, or the repo has a tag for it | `null`, which is common: most runtimes can enforce a format for any model |

Languages come from `site/data/languages.json` (`tools/language_claims.py`), which the page shows in the same table when
that file exists. Longest input comes from the model's `config.json` and is already in the atlas as `context_length`.

Limits: words that appear only in the prompt text of a template do not count. A claim made only in the prose of
a model card is not read. Custom templates kept outside the Hub entry are missed.
