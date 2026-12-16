---
name: miro-table-analysis
title: "Table filters, grouped totals and row formulas"
description: "Distinguish a calculation down a visible column from a formula across fields in every row."
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Filter rows", "Column total", "Row formula"]
sources:
  - title: "Tables"
    url: "https://help.miro.com/hc/en-us/articles/22760922335506-Tables"
  - title: "Visual numbers in Tables"
    url: "https://help.miro.com/hc/en-us/articles/31356870414610-Visual-numbers-in-Tables"
---

# Table filters, grouped totals and row formulas

Distinguish a calculation down a visible column from a formula across fields in every row.

1. At the top of a Table choose `Filter → Add filter` or `Add filter group`. Set the field, comparison and value. The view updates as you edit.

2. In the field menu choose `Sort ascending` or `Sort descending`. Clear it with `Sort → Delete sort`. Use `Group → Select a field` to divide rows and `Hide group` to exclude a group from view.

3. Click a numeric header → `Show column calculation` → `Sum`, `Average`, `Count`, `Min`, `Max` or `Median`. The footer recalculates over visible records when filtering or grouping changes.

![Filter rows · Column total · Row formula](./assets/diagram.svg)

4. On Business and Enterprise choose `+ → Formula`. Combine numeric fields and constants with `+ − × ÷` and parentheses. An expression like `(A + B) × 0.5` runs independently on every row.

5. For visual comparison choose number or formula field `… → Edit field → Display → Bar`. Set `Min` and `Max` (typically 0–100 for percentages), enable `Conditional colors` for thresholds and save.
