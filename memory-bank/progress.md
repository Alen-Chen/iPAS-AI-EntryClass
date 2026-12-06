# Progress

> Last updated: 2026-12-06 (synced after Typst pipeline commit `e6c09d6`)

## Overview

- Chapters: **32 / 32 done** (Subject 1: 16/16, Subject 2: 16/16)
- Course outlines: 2 / 2 done
- Reference-book TOCs: 2 / 2 done (Subject 1 TOC is the 2nd edition)
- Appendices: 0 / 5 (Subject 1 appendices A-E planned)
- README: ✅ rewritten (2026-12-06), committed in `f97851c`
- Book production (`book_project/` Typst pipeline): ✅ pipeline committed
  (`e6c09d6`); print + preview PDFs built for both subjects; preflight
  reports generated (PDF/X-4, ICC, K100, bleed, thickness = PENDING printer
  confirmation; see `activeContext.md` for a known print-PDF drift)

## Subject 1: AI Fundamentals (科目一 人工智慧基礎概論) — 16/16

| Week | Chapter | Status |
| ---: | --- | :---: |
| 1 | 第一章 人工智慧的定義、功能分類與企業應用 | done |
| 2 | 第二章 人工智慧的應用領域與場景選型 | done |
| 3 | 第三章 人工智慧的技術架構與技術選型 | done |
| 4 | 第四章 數據蒐集與數據結構 | done |
| 5 | 第五章 數據清洗與數據轉換 | done |
| 6 | 第六章 數據分析概述 | done |
| 7 | 第七章 中央趨勢與分散程度 | done |
| 8 | 第八章 抽樣變異與機率模型 | done |
| 9 | 第九章 統計推論與假設檢定 | done |
| 10 | 第十章 探索性與驗證性資料分析 | done |
| 11 | 第十一章 機器學習基本原理 | done |
| 12 | 第十二章 機器學習三大類型 | done |
| 13 | 第十三章 數據處理、特徵工程與模型訓練 | done |
| 14 | 第十四章 模型評估與調參 | done |
| 15 | 第十五章 深度學習基礎與生成式AI模型概觀 | done |
| 16 | 第十六章 鑑別式AI與生成式AI：原理差異與整合應用 | done |

## Subject 2: Generative AI Application & Planning (科目二 生成式AI應用與規劃) — 16/16

| Week | Chapter | Status |
| ---: | --- | :---: |
| 1 | 第一章 NoCode/LowCode 基本概念 | done |
| 2 | 第二章 NoCode/LowCode 平台優勢與挑戰 | done |
| 3 | 第三章 生成式AI與NoCode/LowCode的結合方式 | done |
| 4 | 第四章 NoCode/LowCode 的產業應用案例 | done |
| 5 | 第五章 選擇NoCode/LowCode平台的考量因素 | done |
| 6 | 第六章 NoCode/LowCode 的風險管理 | done |
| 7 | 第七章 案例演練與討論：NoCode/LowCode 應用 | done |
| 8 | 第八章 生成式AI的核心技術與工作原理 | done |
| 9 | 第九章 生成式AI市場價值與產業影響 | done |
| 10 | 第十章 生成式AI工具與技術趨勢 | done |
| 11 | 第十一章 生成式AI的應用領域與實踐案例 | done |
| 12 | 第十二章 案例演練與討論：生成式AI工具應用 | done |
| 13 | 第十三章 生成式AI的道德與法律問題 | done |
| 14 | 第十四章 生成式AI導入策略與評估標準 | done |
| 15 | 第十五章 生成式AI導入流程與案例分析 | done |
| 16 | 第十六章 複習與綜合討論 | done |

## Book Production (`book_project/` — Typst A5 saddle-stitch pipeline)

> Page counts per the committed preflight reports; see `activeContext.md`
> for the known on-disk drift of the print PDFs.

| Item | Subject 1 | Subject 2 |
| --- | :---: | :---: |
| Pipeline scripts, templates, config | ✅ | ✅ |
| Markdown → Typst conversion (16 chapters) | ✅ | ✅ |
| `book_print.pdf` (A5 + 3 mm bleed) | ✅ 272 pp | ✅ 312 pp |
| `book_preview.pdf` (A5, bookmarks) | ✅ 269 pp | ✅ 311 pp |
| Content audit (16/16 chapters, 0 errors) | ✅ | ✅ |
| Layout audit + preflight reports | ✅ | ✅ |
| PDF/X-4, ICC, K100, bleed, thickness | ⏳ printer confirmation | ⏳ printer confirmation |

## To-Do (Priority Order)

1. [x] Rewrite `README.md` (progress table, links, badges adapted to
   subject folders) — done 2026-12-06, committed in `f97851c`
2. [x] Decide the fate of `LICENSE-CODE` and `tools/sync_progress.py` —
   resolved: both deleted, committed in `f97851c` (decisions #7/#9)
3. [x] Book publishing pipeline (Typst) — committed in `e6c09d6`; supersedes
   the old Pandoc/mdBook export idea
4. [ ] Fix print-PDF drift: re-run `make_print_pdf.py` + `validate.py`
   (see `activeContext.md` for commands)
5. [ ] Printer confirmations: PDF/X version, ICC profile, K100 CMYK, bleed,
   saddle-stitch thickness → finalize `print_preflight.md`
6. [ ] Subject 1 Appendix A: official exercise questions & errata
   cross-reference
7. [ ] Subject 1 Appendix B: Chinese-English glossary
8. [ ] Subject 1 Appendix C: AI governance & data-privacy regulation quick
   reference (extended)
9. [ ] Subject 1 Appendix D: recommended bibliography
10. [ ] Subject 1 Appendix E: 16-week teaching schedule & chapter mapping

## Legend

done = complete; in progress = being worked on; [ ] = to do
