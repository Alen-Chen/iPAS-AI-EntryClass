# Tech Context

## Content Toolchain

- **Markdown**: all content is written in Markdown (tables, blockquotes,
  badge syntax).
- **Git**: version control; commit messages follow the English imperative
  style (e.g., "Update chapter titles and terminology across course
  materials").

## Export (Planned, Not Yet Configured)

- Target artifacts: PDF / EPUB / HTML.
- Tooling: Pandoc or mdBook (see the export-artifacts section of
  `.gitignore`: `book/`, `_export/`).
- No configuration files exist yet; export setup is a pending task.

## Development Environment

- OS: Linux (working directory `/mnt/sdcard/IPAS_AI`).
- Python: 3.14.10, project-local `.venv` (pip only; no third-party packages
  installed).
- Editor: VS Code (`.vscode/` is gitignored).

## Helper Tools

- `tools/sync_progress.py` (Python 3, stdlib only: `glob`, `os`, `re`,
  `sys`): scans chapter files and auto-updates the README progress table —
  chapter links, statuses, completion counts, and the Chapters badge.
  Usage: `python3 tools/sync_progress.py` (write) or `--check` (CI mode,
  exits 1 on drift).
  **Status: deleted from the working tree; recoverable from Git history via
  `git show HEAD:tools/sync_progress.py`.**

## Caveats

- No package dependencies: the sync script uses only the standard library;
  the `.venv` currently has no third-party packages.
- Filenames contain Chinese characters and full-width symbols; scripts must
  handle UTF-8 correctly (all scripts declare `# -*- coding: utf-8 -*-`).
