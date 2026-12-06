# Active Context

> Last updated: 2026-12-06 (README.md rewritten; MIT dual-licensing dropped)

## Current State

- All 32 chapters (Subject 1: 16, Subject 2: 16) exist on disk inside their
  subject folders.
- Both course outlines and both reference-book TOCs are complete (Subject 1
  TOC is the 2nd edition).
- **Restructuring in progress (uncommitted)**:
  - `README.md` was **rewritten from scratch** (2026-12-06, written
    independently of the old README): fresh structure (關於本書／適合誰讀／內容導覽／
    撰寫進度／編撰方式／授權條款／重要聲明／參與貢獻／聯絡方式), all 36 internal
    links verified to resolve, traditional-Chinese only. It exists as a new
    uncommitted working-tree file.
  - `LICENSE-CODE` deletion is now confirmed: MIT dual-licensing was dropped
    and the README licensing table was reduced to CC BY-NC-SA 4.0 only
    (decision #9). `tools/sync_progress.py` remains deleted, its fate still
    undecided.
  - `.gitignore` modified: a Python section was added (`__pycache__/`,
    `*.pyc`).

## Recent Git History

- `c6da3cf` Update chapter titles and terminology across course materials
- `3b7b04b` Add initial draft of AI Fundamentals reference book
- `e3606e7` Create README.md

## Next Steps (Priority Order)

1. Decide the fate of `tools/sync_progress.py`: restore, rewrite, or drop it
   permanently. (The `LICENSE-CODE` question is settled — dropped, decision #9.)
2. Commit the pending changes (new `README.md`, `memory-bank/`, `.gitignore`
   modification, `LICENSE-CODE`/`tools/sync_progress.py` deletions).
3. Subject 1 appendices A-E are still "planned" (see Subject 1 TOC).
4. (Optional) Set up Pandoc/mdBook export configuration to produce
   PDF/EPUB/HTML.

## Notes

- Environment: Linux, Python 3.14.10 (`.venv`), VS Code.
- Official PDFs exist only locally in `official_references/` and are not under
  version control; after a fresh clone they must be obtained separately
  through official channels.
