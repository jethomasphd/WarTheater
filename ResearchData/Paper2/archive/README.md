# Archive — earlier versions of Paper 2

These are superseded drafts, kept so that every earlier number can still be reproduced.
**The current paper is in the parent folder** (`../README.md`).

| Folder | What it is | Status |
|---|---|---|
| `v1_eight_findings/` | *The Direct Toll Is a Floor*: the original eight-finding paper (mediation, moderation, source divergence, etc.) | Superseded. Still runs: `bash run_all.sh` |
| `v2_three_findings/` | *Killed Fast, Left Fragile, Counted Short*: the first three-finding edition | Superseded. Still runs: `bash run_all.sh` |
| `v3_draft/` | `paper2_v3_eugene_edit.docx`, the v3 draft that received the "too dense" feedback, plus `check_draft_finding2.py`, which shows why its Finding 2 was dropped | Reference only |

v1 and v2 need their own `requirements.txt` (they also use `scipy`). Both read the same
frozen v1.2 release, and their only change since they were written is the one-line path
constant in `src/util.py`, updated when they moved into this folder.

Why the current version differs: see `../docs/REVISION_NOTES.md`.
