---
name: notion-table-columns
title: "Table visibility, frozen columns and calculations"
description: "A database column corresponds to a property. Each table view controls how it is shown and summarized."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Table", "Freeze up to column", "Calculate"]
sources:
  - title: "Table view"
    url: "https://www.notion.com/help/tables"
  - title: "Views, filters, sorts & groups"
    url: "https://www.notion.com/help/views-filters-and-sorts"
  - title: "Database properties"
    url: "https://www.notion.com/help/database-properties"
---

# Table visibility, frozen columns and calculations

A database column corresponds to a property. Each table view controls how it is shown and summarized.

1. Add `+ → Table` beside a view. Open the slider menu → `Property visibility` to hide fields with the eye. Drag column headers to reorder.

2. Drag a header boundary for width. Enable `Wrap text` in the column menu to show long values on multiple lines.

3. Choose `Freeze up to column` on the last header to keep at the left during horizontal scrolling. Use `Unfreeze column` to release it.

![Table — Property order · Freeze up to column — Fixed left edge · Calculate — 2 + 3 + 4 = 9](./assets/diagram.svg)

4. Open a column header → `Calculate`. `Count all` counts rows, `Count not empty` excludes blanks and `Count unique values` collapses duplicates.

5. Use `Sum` or `Median` on numbers, `Date range` for the span from earliest to latest. Filter the view to change which rows contribute.
