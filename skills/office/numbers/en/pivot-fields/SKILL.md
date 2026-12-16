---
name: numbers-pivot-fields
title: "Pivot fields, nesting and swapping axes"
description: "Route fields to Rows, Columns and Values and change the layout of multiple measures."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Pivot Options", "Rows", "Columns", "Values", "Swap Fields"]
sources:
  - title: "Add and arrange pivot table data in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/add-and-arrange-pivot-table-data-tanab792c2e4/16.0/mac/1.0"
  - title: "Intro to pivot tables in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/tan7ce76e776/mac"
  - title: "Change how pivot table data is sorted, grouped, and more in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/change-pivot-table-data-sorted-grouped-tan60cc92dcc/15.4/mac/1.0"
---

# Pivot fields, nesting and swapping axes

Route fields to Rows, Columns and Values and change the layout of multiple measures.

1. Select the pivot and open `Organize > Pivot Options`. Check a field for automatic placement. Numeric fields go to **Values**, others to **Rows** or **Columns**.

2. Drag fields directly to control placement. Put an identifier with numeric codes into **Rows** to group by the codes instead of summing them.

3. Order sets the hierarchy. Drag a second field below the first in **Rows** to nest it. Under **More Actions** beside Rows or Columns choose **Swap Column and Row Fields** to exchange axes.

![Rows → Region → Type · Columns → Year → 2025 · 2026 · Values → Sum → Average](./assets/diagram.svg)

4. With several measures, open **More Actions** beside Values. Choose **Show Values as Rows** to stack measures or **Show Values as Columns** to place them side by side.

5. Open **Edit details** beside one field and click **Delete** to remove it. Clearing a section removes all its fields. Neither action deletes source columns.
