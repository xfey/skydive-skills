---
name: numbers-headers-footers
title: "Header rows, header columns and footer totals"
description: "Convert edge cells into labels, freeze them for scrolling and keep totals aligned with growing columns."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Headers & Footer", "Freeze Header Rows", "SUM", "Header Columns"]
sources:
  - title: "Add or remove rows and columns in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/add-or-remove-rows-and-columns-tan504013a74/mac"
  - title: "Calculate values using data in table cells in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/mac"
  - title: "Print a spreadsheet in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/print-a-spreadsheet-tan0f8a5f969/16.0/mac/1.0"
---

# Header rows, header columns and footer totals

Convert edge cells into labels, freeze them for scrolling and keep totals aligned with growing columns.

1. Click a table and open `Format > Table > Headers & Footer`. Set header columns, header rows and footer rows independently from 0 to 5.

2. Increasing a count converts existing edge cells in place. Insert a blank row above data first if the current first row must stay in the body.

3. Name column B in its header. In its footer enter `=SUM(B)` or use the unique header name, for example `=SUM(Amount)`. The column reference covers body values.

![Header → Amount → Freeze · Body → 12 + 18 → + 5 · Footer → SUM(B) → 30 → 35](./assets/diagram.svg)

4. Insert body rows above the footer to extend the total. A fixed range such as `B2:B8` can omit entries added beyond its end.

5. In the same pop-up menus select **Freeze Header Rows** or **Freeze Header Columns**. For repeated headings on paper use the separate print settings.
