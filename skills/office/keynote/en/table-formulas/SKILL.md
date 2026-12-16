---
name: keynote-table-formulas
title: "Table formulas and absolute cell references"
description: "Build calculations from ranges, preserve selected coordinates and paste a result as a value."
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Formula Editor", "Preserve Row", "Preserve Column", "Function Browser"]
sources:
  - title: "Calculate values using data in table cells in Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/calculate-values-using-data-in-table-cells-tanfb0588a84/16.0/mac/1.0"
  - title: "Keyboard shortcuts for Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/keyboard-shortcuts-tanfde4a3e6d/mac"
---

# Table formulas and absolute cell references

Build calculations from ranges, preserve selected coordinates and paste a result as a value.

1. Select a result cell and type `=` to open the Formula Editor. Enter `=SUM(B2:B5)` including the initial equals sign, or double-click a function in the Function Browser.

2. Click a cell or drag across a range to insert a reference. A comparison such as `=A2>B2` returns a Boolean value.

3. Click a reference token’s triangle and select **Preserve Row** or **Preserve Column**. In `B$2` the row stays fixed when copied. `$B$2` fixes both coordinates.

![Range — B2:B5 · Preserve Row — B$2 · Result — ⇧⌘V](./assets/diagram.svg)

4. With the reference selected use ⌘K or ⇧⌘K to cycle through modes. Use ⇧⌥ plus an arrow to expand or shrink the range.

5. Return commits, Esc cancels and ⌥Return reopens a formula. Copy a result cell and press ⇧⌘V at the destination to paste just the value.
