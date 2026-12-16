---
name: libreoffice-calc-multiple-operations
title: "Multiple Operations and sensitivity grids"
description: "Substitute row and column inputs into a formula without duplicating the model."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Multiple Operations", "Data Table", "Sensitivity Analysis"]
sources:
  - title: "Applying Multiple Operations"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/multioperation.html"
  - title: "Multiple Operations"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/12060000.html"
---

# Multiple Operations and sensitivity grids

Keep the original formula and its input cells outside the output grid. Use `Data > Multiple Operations` on the grid selection.

1. For one variable list trial values vertically. Select them and the adjacent blank result column. Point **Formulas** at the original formula.

2. **Column input cell** is the original input to replace with each value down the column. For horizontal trials use **Row input cell**.

![Top row · Left column · Interior](./assets/calc-multiple-operations.svg)

3. For two variables put the formula reference in the upper-left corner, alternatives across the top and down the left, and select the full rectangle.

4. Map each axis to its original input cell. Interior cells calculate one pair per intersection without overwriting the model inputs.
