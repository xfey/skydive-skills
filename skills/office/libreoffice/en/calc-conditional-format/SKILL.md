---
name: libreoffice-calc-conditional-format
title: "Conditional styles and visual scales"
description: "Order style rules and set thresholds for bars, color scales and icons."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Conditional Formatting", "Data Bar", "Color Scale"]
sources:
  - title: "Conditional Formatting"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/05120000.html"
  - title: "Conditional Formatting - All cells"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/05120400.html"
  - title: "Conditional Formatting - Manage Conditions"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/05120500.html"
---

# Conditional styles and visual scales

Choose `Format > Conditional > Condition` for a selected range. Enable `Data > Calculate > AutoCalculate` for live updates.

1. Compare each cell value against a threshold and assign a cell style. Manual formatting remains underneath the conditional style.

2. Order overlapping rules with the most specific first. The first true condition supplies the style.

![Styles · Bars · Icons](./assets/calc-conditional-format.svg)

3. For all cells, choose a color scale, data bar or icon set. Use fixed bounds for comparison across ranges or min/max for local contrast.

4. Open `Format > Conditional > Manage` to edit the address range or reorder conditions inside a rule set.
