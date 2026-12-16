---
name: numbers-autofill
title: "Autofill handles and sequence patterns"
description: "Extend a formula, repeat a format or extrapolate two seed values with the keyboard."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Autofill", "Sequences", "Relative References"]
sources:
  - title: "Autofill cells in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/autofill-cells-tan0e1129cf6/mac"
  - title: "Keyboard shortcuts for Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/keyboard-shortcuts-tana45192591/mac"
  - title: "Calculate values using data in table cells in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/mac"
---

# Autofill handles and sequence patterns

Extend a formula, repeat a format or extrapolate two seed values with the keyboard.

1. Select a body cell and point at the selection border. Drag the yellow dot across adjacent cells to repeat its value or formula and formatting.

2. To continue a pattern, start with two adjacent body cells such as 2 and 5. Select both before dragging to produce 8, 11 and so on.

3. Press `⌘\` to enter autofill mode. Extend the yellow outline with arrow keys, then press Return.

![Seeds → 2 · 5 → Step +3 · Handle → Drag ↓ → 8 · 11 · Formula → =B2×2 → =B3×2](./assets/diagram.svg)

4. Use `⌥⌘\` to fill from the row above or `⌃⌘\` from the previous column. Existing destination contents are overwritten. Comments stay behind.

5. Relative formula references move with each copy. In the Formula Editor open the reference triangle and preserve the row or column that should stay fixed.
