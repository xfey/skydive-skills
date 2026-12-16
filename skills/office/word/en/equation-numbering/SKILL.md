---
name: word-equation-numbering
title: "Centered equations with right-aligned SEQ numbers"
description: "Align an equation independently of its number and keep the counter live for later cross-references."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Equation numbering", "SEQ", "Center tab", "Right tab"]
sources:
  - title: "Linear format equations using UnicodeMath and LaTeX in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/linear-format-equations-using-unicodemath-and-latex-in-word"
  - title: "Insert or add tab stops in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/insert-or-add-tab-stops"
  - title: "Field codes: Seq (Sequence) field | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/field-codes-seq-sequence-field"
---

# Centered equations with right-aligned SEQ numbers

Two **tab stops** separate the equation center from the number’s right edge. A **SEQ** field supplies a repeatable counter.

1. Start an unindented, left-aligned paragraph. Open `Format > Tabs` (Windows `Home > Paragraph > Tabs`). For 16 cm of text width set **Center** at 8 cm and **Right** at 16 cm with no leader.

2. Press Tab, insert an inline equation via `Insert > Equation` and exit the math region with the right arrow. Press Tab again to reach the number position.

![Two tab stops across a 16 cm text area](./assets/equation-numbering.svg)

3. Type parentheses and insert `{ SEQ Eq \* ARABIC }` between them with `⌘F9` (`Ctrl+F9`). Press `F9`. Copy the entire paragraph for subsequent equations and update the selected sequence fields.

4. Bookmark the number via `Insert > Bookmark` and reference its text with **Cross-reference**. For tall display equations use a borderless three-cell row with equal outer widths to preserve the center.
