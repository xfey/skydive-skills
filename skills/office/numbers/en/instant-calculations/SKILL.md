---
name: numbers-instant-calculations
title: "Instant calculations and drag-to-insert formulas"
description: "Inspect selection statistics and turn a window-bottom result into a live table formula."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Instant Calculations", "Sum", "Average", "Formula Editor"]
sources:
  - title: "Quickly calculate a sum, average, and more in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/tan64d39ee67/mac"
  - title: "Calculate values using data in table cells in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/mac"
  - title: "Copy, move, or delete cell content in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/copy-move-or-delete-cell-content-tan90d4d2a40/mac"
  - title: "Select cells, rows, and columns in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/select-cells-rows-and-columns-tan8355845e5/mac"
---

# Instant calculations and drag-to-insert formulas

Inspect selection statistics and turn a window-bottom result into a live table formula.

1. Select a range of numeric cells or click a row number or column letter. The **Smart Cell View** at the bottom of the window shows the sum, average, minimum and maximum.

2. Click the gear beside the calculations to add or remove functions. Drag the displayed calculations horizontally to reorder them.

3. Change the selection to recalculate the strip. For B2:B4 containing 4, 8 and 12, the sum reads 24 and the average reads 8. Select just one cell to inspect its underlying value or formula.

![Selection → B2:B4 → 4 · 8 · 12 · Window bottom → SUM · AVERAGE → 24 · 8 · Drag to B5 → =SUM(B2:B4) → 24](./assets/diagram.svg)

4. Drag the sum from the window bottom into an empty cell outside the selection. Double-click the destination to see the inserted formula and adjust the range token.

5. Editing a source value now updates the destination. For a fixed record, copy that formula cell and choose `Edit > Paste Formula Results` (⇧⌘V) at the desired location.
