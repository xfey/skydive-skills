---
name: numbers-pivot-filters
title: "Pivot filters and highest or lowest groups"
description: "Filter field members and isolate top or bottom totals after grouping."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Quick Filter", "Sort Groups by", "Top N", "Bottom N"]
sources:
  - title: "Filter data in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/filter-data-tan28bd63a8a/mac"
  - title: "Change how pivot table data is sorted, grouped, and more in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/change-pivot-table-data-sorted-grouped-tan60cc92dcc/15.4/mac/1.0"
  - title: "Create a snapshot of a table in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/create-a-snapshot-of-a-table-tandce4782b0/mac"
---

# Pivot filters and highest or lowest groups

Filter field members and isolate top or bottom totals after grouping.

1. Select a pivot header cell, row or column. Open its reference arrow and choose **Quick Filter** to include or exclude individual row or column groups.

2. Open `Organize > Filter > Add a Filter` for field-based rules. Choose a field and condition. Filtering has its own tab alongside **Pivot Options**.

3. Choose **Match All Filters** or **Match Any Filters** at the top. Turn off **Filters** to restore all members without clearing the saved tests.

![Groups → A · B · C → 20 · 50 · 30 · Top 2 → B · C → 50 · 30 · Bottom 2 → A · C → 20 · 30](./assets/diagram.svg)

4. For top or bottom groups, open `Pivot Options > Rows > Edit details > Sort Groups by`. Pick the summarized measure and sort descending for the highest or ascending for the lowest.

5. Keep the first N group names in **Quick Filter** or copy their visible results. This is a fixed membership list. After refresh, clear it and rank again to include new leaders.
