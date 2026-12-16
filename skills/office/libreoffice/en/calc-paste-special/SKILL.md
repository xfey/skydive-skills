---
name: libreoffice-calc-paste-special
title: "Paste Special and arithmetic updates"
description: "Transfer values or formats, transpose ranges and combine numbers in place."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Paste Special", "Transpose", "Skip Empty Cells"]
sources:
  - title: "Calc Paste Special"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/pastespecialcalc.html"
  - title: "Formula to Value"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/formula2value.html"
---

# Paste Special and arithmetic updates

Copy the source range. At the destination use `Edit > Paste Special > Paste Special` or press `⌘⇧V` (`Ctrl+Shift+V`).

1. Clear the all-content option to choose text, numbers, dates or formulas independently. Exclude formats to keep destination styling.

2. Select an arithmetic operation to combine each copied number with the corresponding destination. Subtraction uses destination minus source.

![Contents · Operation · Transpose](./assets/calc-paste-special.svg)

3. **Skip empty cells** preserves destinations opposite blank source cells. **Transpose** turns rows into columns.

4. To freeze existing results in place select the formulas and use `Data > Calculate > Formula to Value`. The cells lose their dependencies.
