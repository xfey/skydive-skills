---
name: numbers-transpose
title: "Transpose rows and columns"
description: "Exchange the axes of one table and account for headers, footers and linked data."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Transpose Rows and Columns", "Footer", "Chart References"]
sources:
  - title: "Rearrange rows and columns in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/tan0403655e1/mac"
  - title: "Add or delete a table in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/add-or-delete-a-table-tandfc7ebc28/16.0/mac/1.0"
  - title: "Calculate values using data in table cells in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/mac"
---

# Transpose rows and columns

Exchange the axes of one table and account for headers, footers and linked data.

1. Click the table and choose `Table > Transpose Rows and Columns`. This acts on one table. Shared spreadsheets and tables supplying pivot data cannot be transposed.

2. The first row becomes the first column. B3 moves to C2. A table with 12 rows and 4 columns becomes 4 rows by 12 columns.

3. Header rows become header columns and footers become the rightmost columns. Widths and heights reset to defaults. Sort and filter rules are discarded.

![Before → A B C → 1 2 3 · Axes → 2 × 3 → 3 × 2 · After → A 1 · B 2 → C 3](./assets/diagram.svg)

4. To transpose just a block, copy its cells, click blank sheet space and paste as a separate table. Transpose that table to retain the source layout.

5. Chart references follow the transposed data. Most formulas update automatically. Click any warning in a result cell to locate a reference that could not be rewritten.
