---
name: excel-split-clean-rejoin-tags
title: "TEXTSPLIT and TEXTJOIN with mixed delimiters and deduplication"
description: "Normalize delimiters, split into rows, trim whitespace and join distinct values in first-seen order."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [TEXTSPLIT, TEXTJOIN, SUBSTITUTE, UNIQUE, tags]
sources:
  - title: "TEXTSPLIT function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/textsplit-function"
  - title: "TEXTJOIN function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/textjoin-function"
  - title: "Excel TEXTJOIN 函数 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-textjoin-function/"
  - title: "Keyboard shortcuts in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/excel/keyboard-shortcuts-in-excel"
---

# TEXTSPLIT and TEXTJOIN with mixed delimiters and deduplication

TEXTSPLIT uses separate column and row delimiters. In `A， B;A,,C` in A2 punctuation separates values. Use a CSV importer if commas can occur inside quoted fields.

1. Normalize punctuation in B2 with `=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(A2,"，",","),";",","),"；",",")`.

2. In D2 enter `=TRIM(TEXTSPLIT(B2,,",",TRUE))`. The blank second argument places the delimiter in the row slot. TRUE skips adjacent delimiters. **Shift+F3** opens **Formula Builder** on Mac or **Insert Function** on Windows to inspect the argument slots.
3. Use `=UNIQUE(D2#)` in E2 to keep the first occurrence of each cleaned tag.

![Four items collapse to three tags](./assets/split-clean-rejoin-tags.svg)

4. In C2 enter `=TEXTJOIN(", ",TRUE,E2#)`. Empty items left after trimming are ignored.

5. For many records replace C2 with `=IF(B2="","",TEXTJOIN(", ",TRUE,UNIQUE(TRIM(TEXTSPLIT(B2,,",",TRUE)))))`. Fill B:C down without the spill helpers.
