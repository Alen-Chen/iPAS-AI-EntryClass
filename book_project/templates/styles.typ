// styles.typ — 設計系統：色彩、引用框、資訊框。
// 由 book.typ 以 #import 引入；show/set 規則寫於 book.typ（Typst 無法 import show 規則）。

// ── 色彩系統（黑白為主；彩色须可灰階辨識）──
#let chapter-accent = rgb("#1F3A5F")   // 深藍：章節識別／主要標題
#let body-color = rgb("#000000")       // 100% K 黑：正文
#let secondary-color = rgb("#404040")  // 深灰：次要文字
#let info-bg = rgb("#F2F2F2")          // 淺灰：資訊框背景
#let exam-accent = rgb("#1F4E79")      // 少量藍：考試重點
#let rule-color = rgb("#BBBBBB")       // 分隔線／表格框
#let code-bg = rgb("#F5F5F5")          // 程式碼背景

// ── 引用框（指引原文、版本說明等）──
#let quote-box(body) = block(
  above: 6pt, below: 6pt,
  inset: 10pt,
  fill: rgb("#F7F7F7"),
  stroke: (left: 3pt + chapter-accent),
)[#body]

// ── 資訊框（考試重點／核心觀念／名詞解釋／實務案例／注意事項／常見錯誤）──
// 僅用於原稿已有明確標記者；kind 為標籤文字，不重新定義一般文字。
#let info-box(kind, body) = block(
  above: 8pt, below: 8pt,
  inset: 10pt,
  fill: info-bg,
  stroke: 0.75pt + chapter-accent,
  radius: 3pt,
)[
  #set text(size: 9.5pt)
  #text(fill: chapter-accent, weight: "bold")[#kind]
  #v(4pt)
  #body
]

// ── 〔延伸〕／〔補充〕行內高亮標示（取代舊〔延伸〕〔補充〕括號標記）──
// 設計原則：灰階可辨識。延伸＝琥珀黃（較亮 L*≈87）、補充＝藍（較深 L*≈70），明確區隔。
// 以字串引數呼叫（#mark-extend("延伸")），避免方括號與表格儲存格括號跳脫衝突。
#let mark-extend-bg = rgb("#FFD54F")
#let mark-supplement-bg = rgb("#29B6F6")
#let mark-extend(text) = box(fill: mark-extend-bg, inset: (x: 1.5pt, y: 0.5pt), radius: 2pt)[#text]
#let mark-supplement(text) = box(fill: mark-supplement-bg, inset: (x: 1.5pt, y: 0.5pt), radius: 2pt)[#text]
