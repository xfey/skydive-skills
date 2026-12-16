---
name: numbers-absolute-references
title: "Preserve row and column references"
description: "Control which coordinates change when a formula is filled down or across."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Preserve Row", "Preserve Column", "Absolute References"]
sources:
  - title: "Calculate values using data in table cells in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/mac"
  - title: "Keyboard shortcuts for Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/keyboard-shortcuts-tana45192591/mac"
  - title: "Autofill cells in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/autofill-cells-tan0e1129cf6/mac"
---

# Preserve row and column references

Control which coordinates change when a formula is filled down or across.

1. Double-click a formula and click the triangle on a colored reference token. Select **Preserve Row** or **Preserve Column** for each endpoint of a range.

2. A dollar sign locks the following coordinate during copying. One column right and one row down, `B2` becomes `C3` and `$B$2` stays fixed.

3. For the same move, `B$2` becomes `C$2`, while `$B2` becomes `$B3`. Use `=$A2*B$1` to combine a left-hand numeric column with a top row of factors.

![Relative → B2 → C3 · Preserve row → B$2 → C$2 · Preserve both → $B$2 → $B$2](./assets/diagram.svg)

4. With a reference selected in the editor, use ⌘K or ⇧⌘K to cycle forward or backward through the combinations. Use ⌥⌘K or ⌥⇧⌘K for range endpoints.

5. For an expanding total enter `=SUM($B$2:B2)` in C2. Drag the yellow autofill handle down to make C3 sum B2 through B3.
