---
name: numbers-formula-results
title: "Compare values and paste formula results"
description: "Turn a comparison into a Boolean result and freeze calculated values for reuse."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Comparison Operators", "IF", "Paste Formula Results"]
sources:
  - title: "Calculate values using data in table cells in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/mac"
  - title: "Copy, move, or delete cell content in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/copy-move-or-delete-cell-content-tan90d4d2a40/mac"
  - title: "Keyboard shortcuts for Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/keyboard-shortcuts-tana45192591/mac"
---

# Compare values and paste formula results

Turn a comparison into a Boolean result and freeze calculated values for reuse.

1. Select a result cell and type `=`. Click the first operand, type a comparison operator, click the second cell and press Return.

2. Use `=B2=C2` for equality and `=B2<>C2` for inequality. The other operators are `>`, `>=`, `<` and `<=`. A comparison returns TRUE or FALSE.

3. To return a number instead, wrap the test in `=IF(B2>=C2,B2-C2,0)`. The first argument controls which of the two expressions supplies the result.

![Inputs → B2 · C2 → 12 · 10 · Formula → =B2 ≥ C2 → TRUE · ⇧⌘V → TRUE → Static value](./assets/diagram.svg)

4. Select calculated cells, press ⌘C, click the destination and choose `Edit > Paste Formula Results` (⇧⌘V). The pasted values stop tracking the inputs.

5. Pasting back over the original range replaces the formulas. For another live calculation use ordinary ⌘V, which adjusts relative references for the destination.
