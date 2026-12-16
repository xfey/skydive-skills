---
name: libreoffice-calc-subtotals
title: "Subtotals and nested outlines"
description: "Insert grouped summary formulas and collapse detail rows."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Subtotals", "Group By", "Outline"]
sources:
  - title: "Using Subtotals Tool"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/subtotaltool.html"
  - title: "1st, 2nd, 3rd Group"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/12050100.html"
  - title: "Options"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/12050200.html"
---

# Subtotals and nested outlines

Select the labeled range and choose `Data > Subtotals`. Calc inserts summary rows into the data.

1. In the first group choose the grouping field, tick each column to summarize and select its function, such as Sum or Average.

2. Use the second and third groups for nested breaks. Put the broadest grouping first.

![Level 1 · Level 2 · Level 3](./assets/calc-subtotals.svg)

3. Enable presorting in options if equal keys are scattered. Without sorting each contiguous run can form a separate group.

4. Use outline level buttons to collapse detail. Reopen **Subtotals** and use its remove action to clear generated rows and grouping.
