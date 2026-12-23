# Snapshots

Fixed copies of the atlas. A snapshot never changes after it is made, so results based on it can be checked later. Cite the snapshot you used; the first row is the newest.

| Snapshot | Status |
|---|---|
| `2026-12.2` | Corrects 2026-12.1 |
| `2026-12.1` | Kept for the record; use 2026-12.2 |

Each folder holds the data (`atlas-<snapshot>.json`), its checksum, a changelog, the list of raw input files with checksums, and the rule checks before and after the corrections. `2026-12.2/frozen/` holds the definitions and licenses as they were then. `fix-*/` holds the code patch behind each correction.

The data changes every day in `site/data/atlas.json`; snapshots are monthly ([how they are named](../docs/live_updates.md#snapshot-naming)). `NEXT_FIXES.md` lists known problems for a later one.
