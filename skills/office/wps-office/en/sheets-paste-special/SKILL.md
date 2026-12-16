---
name: wps-office-sheets-paste-special
title: "Paste Special operations and transpose"
description: "Copy results or formulas, turn rows into columns and apply a constant to a selection."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Paste Special", "Copy", "Transpose", "Multiply"]
sources:
  - title: "WPS Sheets Copy, Paste, and Cut Feature Guide for Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2117075742333513730-wps-sheets-copy-paste-and-cut-feature-guide-for-mac"
  - title: "WPS Sheets Copy, Paste, and Cut Feature Guide"
    url: "https://help.wps.com/c/wps-sheets-quick-start/2101962058915512321-wps-sheets-copy-paste-and-cut-feature-guide"
  - title: "How to use the paste special function"
    url: "https://www.wps.com/academy/how-to-use-the-paste-special-function/1863217/"
  - title: "表格的多种粘贴方式 选择性粘贴-WPS学堂"
    url: "https://www.wps.cn/learning/course/detail/id/332087.html"
---

# Paste Special operations and transpose

In Spreadsheets copy cells with `⌘C` (`Ctrl+C`), select the first output cell and open `Home > Paste > Paste Special` (Windows `Ctrl+Alt+V`). Copying a cell range exposes more options than copying text inside one cell.

1. **Values** fixes the current results. **Formulas** keeps calculations and shifts relative references by the paste offset. Include number formats to retain date or percentage displays.

2. Use **Transpose** in the full dialog to flip rows and columns. A 2 × 3 source occupies 3 × 2 cells. Place the result outside the original block.

![Copy · Transpose · Multiply](./assets/sheets-paste-special.svg)

3. For arithmetic, copy a cell holding 0.7, select the numeric targets and choose **Operation > Multiply**. Each destination value is scaled once. Repeating compounds the change.

4. Choose **Paste Link** for references that follow source edits. Enable **Skip blanks** to preserve existing entries under empty source cells.
