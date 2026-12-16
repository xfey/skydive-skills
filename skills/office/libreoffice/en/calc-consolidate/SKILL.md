---
name: libreoffice-calc-consolidate
title: "Consolidate by position or labels"
description: "Aggregate several ranges into a new block and optionally retain links."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Consolidate", "Row Labels", "Source Links"]
sources:
  - title: "Consolidating Data"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/consolidate.html"
  - title: "Consolidate"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/12070000.html"
---

# Consolidate by position or labels

Open `Data > Consolidate` and choose an aggregation function such as Sum, Count or Average.

1. Select each source range and add it to the list. Include headings when they will serve as matching keys.

2. Leave label matching off for identical layouts. Values at corresponding offsets are combined regardless of their headings.

![Sources · Match · Output](./assets/calc-consolidate.svg)

3. Enable row or column labels for reordered sources. Identical label text determines which rows or columns are aggregated.

4. Specify the destination’s upper-left cell. **Link to source data** produces linked detail and summary formulas. Without links the output is a snapshot.
