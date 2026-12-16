---
name: libreoffice-calc-array-formulas
title: "Array results and matrix entry"
description: "Enter multi-cell formulas, size FILTER results and edit a matrix as a unit."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Array Formulas", "Matrix Entry", "FILTER"]
sources:
  - title: "Entering Matrix Formulas"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/matrixformula.html"
  - title: "Array Functions"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/04060107.html"
  - title: "FILTER function"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/func_filter.html"
---

# Array results and matrix entry

Use `Insert > Function` for the wizard or type in the formula bar. Use matrix entry when a formula returns several cells, including functions imported from dynamic-array workbooks.

1. For a fixed result select the destination first. For example, select three rows by two columns for `=TRANSPOSE(A1:C2)`.

2. Confirm with `⌘⇧Return` (`Ctrl+Shift+Enter`). Calc displays braces around the matrix formula. Do not type the braces.

![Source · TRANSPOSE · Result](./assets/calc-array-formulas.svg)

3. For a data-dependent result enter `=FILTER(A2:B20;B2:B20>0;"")` from a single empty cell with room below and to the right. Matrix entry can size the initial result.

4. A fixed matrix keeps its original dimensions even if the number of matches changes. Select the whole result with `⌘/` (`Ctrl+/`) on the numeric keypad. Re-enter it if the dimensions change.
