---
name: word-columns-breaks
title: "Columns, balancing and manual column breaks"
description: "Confine columns to a text range, set unequal widths and control where text advances to the next column."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Columns", "Column Break", "Continuous", "Equal column width"]
sources:
  - title: "Insert a column break | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/insert-a-column-break"
  - title: "Insert a section break | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/insert-a-section-break"
  - title: "Keyboard shortcuts in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/word/keyboard-shortcuts-in-word"
---

# Columns, balancing and manual column breaks

Word fills each column downward before moving right in left-to-right text. A continuous section break can end the column area mid-page.

1. Select full paragraphs and choose `Layout > Columns > More Columns` (Mac also `Format > Columns`). Apply to **Selected text** to keep surrounding paragraphs full width.

2. Set **Number of columns** and **Spacing**. Clear **Equal column width** to edit individual widths. **Line between** draws a rule in the gap.

![Text flow in a two-column section](./assets/columns-breaks.svg)

3. Insert `Layout > Breaks > Column` with `⌘⇧Return` (`Ctrl+Shift+Enter`) to force following text into the next column. In the last column it advances to the next page.

4. To balance the last columns, end the range with `Breaks > Continuous` and set the following section to **One** column. Manual column breaks can override the balance.
