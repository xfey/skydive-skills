---
name: notion-formula-relation-lists
title: "Formula lists across relations with filter, map and sum"
description: "A relation returns a list of pages even when limited to one page. Formulas 2.0 can read each page’s properties directly."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Formulas 2.0", "map()", "filter()", "sum()"]
sources:
  - title: "Intro to formulas"
    url: "https://www.notion.com/help/formulas"
  - title: "Formula syntax & functions"
    url: "https://www.notion.com/help/formula-syntax"
  - title: "Relations & rollups"
    url: "https://www.notion.com/help/relations-and-rollups"
---

# Formula lists across relations with filter, map and sum

A relation returns a list of pages even when limited to one page. Formulas 2.0 can read each page’s properties directly.

1. In `Edit formula` reference a relation named `Items`. On its destination use a checkbox `Done` and numeric `Value`. Substitute exact property names throughout.

2. `prop("Items").filter(current.prop("Done"))` retains checked pages. Inside the predicate, `current` is one related page.

3. `prop("Items").map(current.prop("Value"))` returns a number list. Filter first if the condition needs a different property on the same page.

![filter(…) — Keep checked pages · map(…) — 2, 4 · sum() — 6](./assets/diagram.svg)

4. Combine them as `prop("Items").filter(current.prop("Done")).map(current.prop("Value")).sum()`. Checked values 2 and 4 return 6.

5. Use `.length()` on the filtered pages for a count. Use `.first()` when you need one page and guard an empty list with `empty()` first.
