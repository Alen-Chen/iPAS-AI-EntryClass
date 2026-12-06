# Decision Log

| # | Date | Decision | Rationale |
| --- | --- | --- | --- |
| 1 | 2026 | Dual licensing: text under CC BY-NC-SA 4.0, code under MIT | CC terms are designed for textual works: they preserve copyright, bar commercial use, and ShareAlike prevents closed absorption; code gets MIT for maximal adoption |
| 2 | 2026 | Official PDFs are never published with the repo; local cross-checking only | Copyright belongs to ITRI/iPAS; neither the CC nor the MIT license applies to them; avoids infringement |
| 3 | 2026 | Tag out-of-guide content with the extended marker | The official assessment-topic table names themes (AI governance, data privacy) the guide body does not fully expand; tagging lets readers weigh exam priority |
| 4 | 2026 | Incorporate official errata corrections directly into the text | Corrections exist for mean deviation, sampling variation, statistical inference, the Type I/II table, exercise answers, and adoption-evaluation criterion (3); the corrected versions are authoritative |
| 5 | 2026 | Subject 1 TOC raised to a 2nd edition | Adds "AI governance concepts" and "data privacy & security" plus practice-oriented extended sections (3.5, 5.7, 9.5, 14.5, 15.5, 15.6, 16.7) |
| 6 | 2026 | Chapters organized into per-subject folders | Two subjects x 16 chapters each; folder organization keeps the structure clear; README and tool paths adjusted accordingly |
| 7 | 2026-12 | Deleted old `README.md`, `LICENSE-CODE`, `tools/sync_progress.py` (uncommitted) | Part of the folder reorganization; the fate of the latter two is pending until the README rewrite lands |
| 8 | 2026-12-06 | Initialize the Memory Bank (`memory-bank/`, written in English) | Gives AI assistants persistent project context across sessions; content in English for tooling convenience while book content remains Traditional Chinese |
| 9 | 2026-12-06 | Dropped MIT dual-licensing: removed the MIT row from the README licensing table; `LICENSE-CODE` stays deleted | User's explicit choice; all project content (text and code examples alike) is now covered by CC BY-NC-SA 4.0 only, keeping the licensing statement simple and consistent with a repository that ships a single `LICENSE` file |
