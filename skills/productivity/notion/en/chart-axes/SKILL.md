---
name: notion-chart-axes
title: "Bar and line charts, grouping and cumulative totals"
description: "The X axis defines buckets and their order. The Y axis measures each bucket or its running total."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Bar chart", "Line chart", "Cumulative"]
sources:
  - title: "Chart view"
    url: "https://www.notion.com/help/charts"
---

# Bar and line charts, grouping and cumulative totals

The X axis defines buckets and their order. The Y axis measures each bucket or its running total.

1. Choose `+ → Chart` or type `/chart`. Pick vertical or horizontal bars for categories, or a line for a sequence. Free workspaces can create one chart.

2. In `X axis → What to show` choose a property. Use `Sort by` to order groups and the eye icons to exclude selected values.

3. In `Y axis → What to show` choose `Count` for page count or `Sum` for a numeric measure. Use `Group by` for a second breakdown, `None` for one series.

![Bar chart — 2, 3, 1 · Line chart — Per interval · Cumulative — 2, 5, 6](./assets/diagram.svg)

4. Sort X ascending and select count or sum to expose `Cumulative`. Values 2, 3, 1 become 2, 5, 6. Turning it off restores independent buckets.

5. Choose `Style → Color` for a palette. Use `More style options` for grid lines and data labels. A chart displays up to 200 groups and 50 subgroups.
