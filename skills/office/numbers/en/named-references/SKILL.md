---
name: numbers-named-references
title: "Header names and cross-sheet references"
description: "Resolve duplicate labels by qualifying a range with its table and sheet names."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Header Names", "Cell References", "Cross-Sheet", "Cross-Table"]
sources:
  - title: "Calculate values using data in table cells in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/mac"
  - title: "Change Numbers settings on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/change-settings-tan2f9dbf1d8/mac"
  - title: "Add or remove rows and columns in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/add-or-remove-rows-and-columns-tan504013a74/mac"
---

# Header names and cross-sheet references

Resolve duplicate labels by qualifying a range with its table and sheet names.

1. Type `=` in the destination and click a cell in a different table. Numbers includes the table name automatically, as in `=Table 2::B2`.

2. While editing, click another sheet tab and select a range there. `=SUM(Sheet 2::Table 1::C2:C8)` separates the three levels with double colons.

3. Within a table use `=SUM(C)` for a column or `=SUM(2:2)` for a row. Place the result outside the referenced body cells to avoid a circular reference.

![Sheet → Sheet 2 → :: · Table → Table 1 → :: · Range → C2:C8 → SUM](./assets/diagram.svg)

4. Put a unique name in a real header cell, then use `=SUM(Revenue)`. If two tables share a label, click the intended source to insert a qualified reference.

5. In `Numbers > Settings > General`, use **Use header names as labels** under cell references to switch how references appear. This setting applies across spreadsheets.
