# System Patterns & Authoring Conventions

## File Naming Conventions

- Chapter files: `科目X_參考書_第Y章_標題.md` (Y is a Chinese numeral:
  一, 二, ... 十六).
- Course outline: `科目X_科目名稱_課程大綱.md`.
- Reference-book TOC: `科目X_科目名稱_參考書目錄.md`.
- All live inside their subject folder: `科目一_人工智慧基礎概論/` or
  `科目二_生成式AI應用與規劃/`.

## Standard Chapter Anatomy

1. `# 第Y章 標題` (chapter title)
2. Intro blockquote: corresponding course week, corresponding official-guide
   section, version note.
3. `## 本章學習目標` (learning objectives; extended objectives carry the
   〔延伸〕 tag).
4. Body sections numbered `## Y.Z 節名` with subsections `### Y.Z.W`.
5. Chapter-end exercises / quizzes / case discussions (per the TOC plan).

## Content Marking Conventions

- **〔延伸〕 (Extended)**: any content beyond the official study guide is
  tagged with this marker so readers can weigh exam priority.
- **Errata corrections**: corrections from the official errata sheet are
  incorporated directly into the text; the outline/TOC note them where
  relevant.
- Tables are used for classifications and comparisons (e.g., Type I/II error
  table, the five adoption-evaluation criteria, the four adoption phases).

## Authoring Principles

- **Official-guide terminology first**: wherever the official guide has an
  explicit statement (definitions, classifications, processes, terms), the
  guide and its errata-corrected version are authoritative; extended content
  only supplements and contextualizes, never altering exam points.
- Written in Traditional Chinese; proper nouns carry the English term in
  parentheses (e.g., 遺缺值（Missing Value）).
- Each chapter maps to one course-outline week (2 hours: 1 hour lecture +
  1 hour practice/discussion).

## Version-Control Conventions

- Official PDFs and export artifacts (`book/`, `_export/`, `*.pdf`, `*.epub`,
  `*.html`) are excluded via `.gitignore`.
- All changes are traceable in Git history so errata follow-ups can be
  tracked to commits.
- The README progress table was originally kept in sync automatically by
  `tools/sync_progress.py`; that tool was removed in commit `f97851c` and
  the table is maintained manually.
- In `book_project/`, only sources, scripts, templates, `config.yaml`, and
  reports are versioned; generated intermediates (converted chapters,
  assembled book files, PDFs, renders) and `implementation_plan.md` are
  gitignored — see "Book Project Conventions" below.

## Licensing

- All content — text and code examples alike -> CC BY-NC-SA 4.0 (`LICENSE`).
- The former MIT dual-licensing (`LICENSE-CODE`) was dropped on 2026-12-06
  (decision #9); new documents must not reference `LICENSE-CODE`.

## Book Project Conventions (`book_project/`)

- **Source Markdown is read-only**: the pipeline never writes to the subject
  folders; conversions go to `subjects/*/chapters/` only.
- **Generated artifacts are not versioned**: `chapters/*.typ`, `book_*.typ`,
  output PDFs, and `preview_renders/` are rebuildable via `build.py` and
  gitignored; only scripts, templates, `config.yaml`, and reports are
  versioned.
- **Reports are versioned**: each subject keeps `chapter_manifest.md`,
  `content_audit.md`, `layout_audit.md`, and `print_preflight.md` under
  `subjects/*/reports/`.
- **Honest preflight marking**: PASS only for verified checks; unverified
  items (PDF/X-4, ICC, K100 CMYK, bleed, saddle-stitch thickness) stay
  PENDING with an explanation — never claim compliance (decision #11).
- **`config.yaml` is the single source of truth** for book metadata and
  page/design specs; scripts must not hardcode these values.
- Print and preview PDFs are compiled from the same Typst source (two page
  variants), so their content can never diverge.
