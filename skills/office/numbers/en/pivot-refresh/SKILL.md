---
name: numbers-pivot-refresh
title: "Refresh, drill into source rows and copy a snapshot"
description: "Distinguish a recalculated pivot, the records behind one value and a static formatted copy."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Refresh", "Create Table for Source Data", "Copy Snapshot"]
sources:
  - title: "Refresh a pivot table in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/refresh-a-pivot-table-tanaac8c7972/mac"
  - title: "View the source data for a value in a pivot table in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/tan5420e3caa/mac"
  - title: "Create a snapshot of a table in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/create-a-snapshot-of-a-table-tandce4782b0/mac"
---

# Refresh, drill into source rows and copy a snapshot

Distinguish a recalculated pivot, the records behind one value and a static formatted copy.

1. After editing source records, select the pivot and choose `Organize > Pivot Options > Refresh`. The sidebar also shows when the pivot was last refreshed.

2. Refresh reads the configured source. If a new record lies outside a selected source range, extend that range before refreshing.

3. To examine one aggregate, ⌃-click its populated cell and choose **Create Table for Source Data**. A new table on the same sheet contains the headings and contributing rows.

![Refresh → Source → Pivot → Updated totals · Drill down → One value → Source rows · Snapshot → Visible cells → Static table](./assets/diagram.svg)

4. To capture the displayed pivot, expand the detail you want, select the whole table and choose `Edit > Copy Snapshot`. Click blank sheet space and press ⌘V.

5. The snapshot retains formatting and visible values. Hidden rows and columns, disclosure controls, categories and formulas disappear. You can relabel it independently of future refreshes.
