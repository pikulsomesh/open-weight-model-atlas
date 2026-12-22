# Bigger machines and extra tasks

Two additions sit beside the 16 GB atlas and never change it. Neither writes `atlas.json`, the
taxonomy, the compute tiers, the headline counts or a dated snapshot.

| | 24 GB and 32 GB machines | Extra tasks |
|---|---|---|
| Page | `site/bigger.html` | `site/tasks.html` |
| Settings | `data/larger/machines.yaml` | `data/extra/tasks.yaml` |
| Builder | `tools/larger_machines.py` | `tools/extra_tasks.py` |
| Stored inputs | `data/larger/files.json` | `data/extra/scores.json`, `data/extra/hub.json` |
| Site file | `site/data/larger.json` | `site/data/extra_tasks.json` |

Refresh both with `--fetch` (needs the Hugging Face Hub and `HF_TOKEN`; run it on a GitHub runner).
Without `--fetch` the builders use only the stored inputs. Each script stops itself inside 15 minutes,
reads only what it has not read recently, and replaces a file only when the new one is complete.
The settings are not in `config/` because a change there starts a full catalog build.

## Definitions

- **Needs a bigger machine:** a catalog model with no version that fits the 16 GB PC tier
  (`cpu_4c_16g`), and with a version of at least 3.5 bits per weight that fits the bigger machine.
  Models whose memory need is unknown are left out. The 32 GB number includes the 24 GB one.
- **Scored at full size, loss not measured:** the score belongs to the original model, and we have no
  measurement of what the compressed file loses. It is a status, not an evidence level.
- **An extra task is listed** only if at least 10 open models pass the bar (500 downloads a month and
  5 likes) and at least 5 of them have a score in a citable table that compares models side by side.
  The build checks this each time.
- **Scores of extra tasks** are PUBLISHED: copied from the linked source, not repeated here. Scores of
  different tables are never merged or ranked together.

## Adding a table

Add it under its task in `data/extra/tasks.yaml` with the source address, the table number, the date,
who ran the tests, and the Hub repository of each model. Copy numbers from the paper's own table, not
from a summary. Leave a model out when the paper does not make clear which repository it tested.
