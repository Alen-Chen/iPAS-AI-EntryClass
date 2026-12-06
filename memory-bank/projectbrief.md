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
├── official_references/           # Official PDFs (gitignored, private use)
├── memory-bank/                   # This memory bank (AI collaboration)
├── tools/                         # Helper scripts (Python)
├── LICENSE                        # CC BY-NC-SA 4.0 (all content)
└── README.md                      # Project entry point (with progress tables)
```

Note: `tools/` is currently deleted in the working tree pending a decision;
`LICENSE-CODE` has been dropped (MIT dual-licensing discontinued — decision #9).
See `activeContext.md` for the current state.
