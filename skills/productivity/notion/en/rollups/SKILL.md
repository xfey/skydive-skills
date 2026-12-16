---
name: notion-rollups
title: "Rollup inputs, counts, percentages and ranges"
description: "Each rollup follows one relation, reads one property and applies a calculation per source page."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Rollup", "Relation", "Calculate", "Sum"]
sources:
  - title: "Relations & rollups"
    url: "https://www.notion.com/help/relations-and-rollups"
---

# Rollup inputs, counts, percentages and ranges

Each rollup follows one relation, reads one property and applies a calculation per source page.

1. Create and populate a `Relation`. Add a `Rollup` property, then choose the relation, the target property and the calculation in that order.

2. `Show original` retains the source values. `Show unique values` collapses repeats. Use the original list to locate blanks before aggregating.

3. `Count all` counts linked pages. `Count not empty` counts populated entries. `Percent not empty` returns 75% when three of four are populated.

![Relation — 3 linked pages · Property — 2, 3, 4 · Calculate — Sum = 9](./assets/diagram.svg)

4. For numbers choose `Sum` for a total or `Range` for maximum minus minimum. Date properties expose `Earliest date`, `Latest date` and `Date range`.

5. A rollup cannot target another rollup. For a total across source rows, open a numeric rollup column’s `Calculate → Sum`.
