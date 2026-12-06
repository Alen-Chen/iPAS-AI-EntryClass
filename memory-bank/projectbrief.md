# Project Brief

## Project Name

iPAS AI Application Planner (Junior) — Open Reference Book
(iPAS AI 應用規劃師（初級）開放式參考書)

## Core Goal

Write a Traditional Chinese open reference book for the **iPAS "AI Application
Planner (Junior)" certification exam**, so readers can complete the full
knowledge layout in one semester (16 weeks x 2 hours per subject, 2 subjects)
or 32 hours of self-study, and be able to complete a real AI adoption planning
project.

## Copyright Holder

Alen Chen <alenchen@outlook.com>, Copyright (c) 2026.

## Content Structure

- **Subject 1: AI Fundamentals (科目一：人工智慧基礎概論)** — 16 chapters:
  AI concepts, data processing & analysis, machine learning, discriminative vs
  generative AI.
- **Subject 2: Generative AI Application & Planning (科目二：生成式 AI 應用與規劃)**
  — 16 chapters: No Code/Low Code, generative AI applications & tools, adoption
  evaluation & planning.
- Each subject also has a course outline (16-week teaching plan) and a
  reference-book table of contents (chapter plan).

## Publishing

The 32 chapters are typeset into two A5 saddle-stitch reference books via the
`book_project/` Typst pipeline (commit `e6c09d6`): Subject 1《人工智慧基礎概論：
從原理到企業應用》and Subject 2《生成式 AI 應用與規劃》. Each book ships a
print PDF (A5 + 3 mm bleed, page count a multiple of 4, fonts embedded) and a
reading preview PDF, produced from the same Typst source. PDF/X-4, ICC
profile, and CMYK finalization await printer confirmation (see
`book_project/subjects/*/reports/print_preflight.md`).

## Source Material Priority

1. Official "AI Application Planner (Junior) Study Guide" Subject 1/2
   (December 2025 edition, 114年12月版).
2. Official errata sheet (April 2025 edition, 114年04月版) — all corrections
   are already incorporated into the text.
3. Author's professional knowledge and public online materials — marked with
   the 〔延伸〕 (extended) tag.

## Licensing

| Target | License |
| --- | --- |
| All content (text, examples, exercises, and code samples) | CC BY-NC-SA 4.0 (`LICENSE`) |

The former MIT dual-licensing for code (`LICENSE-CODE`) was dropped on
2026-12-06 — see `decisionLog.md` decision #9.

## Key Constraints (Must Not Be Violated)

1. The official PDFs in `official_references/` are copyrighted by the original
   publisher (ITRI/iPAS). They **must never be published with this project**;
   they are excluded via `.gitignore` and are for the author's private
   cross-checking only.
2. This project has **no affiliation, endorsement, or licensing relationship**
   with ITRI or the iPAS program.
3. This book is not official teaching material and not a question bank; actual
   exam scope is defined by the annual exam syllabus (iPAS@itri.org.tw).
4. Official-guide terminology takes precedence: wherever the official guide has
   an explicit statement (definitions, classifications, processes, terms), the
   guide (as corrected by the errata) is authoritative; extended content only
   supplements and never alters exam points.

## Repository Layout

```
IPAS_AI/
├── 科目一_人工智慧基礎概論/      # 16 chapters + course outline + TOC
├── 科目二_生成式AI應用與規劃/    # 16 chapters + course outline + TOC
├── book_project/                  # Typst A5 saddle-stitch publishing pipeline
│   ├── config.yaml                # single source of truth (titles, pages, fonts)
│   ├── scripts/                   # analyze / md2typst / build / print / validate / render
│   ├── templates/                 # styles.typ, chapter.typ (hand-written sources)
│   └── subjects/subject{1,2}/     # reports/ (versioned); chapters/ + output/ (generated, gitignored)
├── official_references/           # Official PDFs (gitignored, private use)
├── memory-bank/                   # This memory bank (AI collaboration)
├── LICENSE                        # CC BY-NC-SA 4.0 (all content)
└── README.md                      # Project entry point (with progress table)
```

Note: `tools/` (sync_progress.py) was removed in commit `f97851c` — the
README progress table is maintained manually. `LICENSE-CODE` has been dropped
(MIT dual-licensing discontinued — decision #9). `implementation_plan.md`
(book-project working document) is gitignored. See `activeContext.md` for the
current state.
