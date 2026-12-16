---
name: numbers-checkboxes
title: "Checkbox states and batch toggles"
description: "Set mixed selections consistently and use the resulting Boolean values in formulas."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Checkbox", "TRUE", "FALSE", "COUNTIF"]
sources:
  - title: "Add controls to cells in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/add-checkboxes-and-other-controls-to-cells-tan2a2aa073d/mac"
  - title: "Use cell conditions in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/highlight-cells-tan93f5de5c3/mac"
---

# Checkbox states and batch toggles

Set mixed selections consistently and use the resulting Boolean values in formulas.

1. Select the input cells and choose `Format > Cell > Data Format > Checkbox`. Click a box to switch its stored state.

2. A checked box represents TRUE or 1. An unchecked box represents FALSE or 0. An unchecked control therefore differs from an empty cell.

3. Select a range of boxes and press **1** to select them all or **0** to clear all checks while retaining the controls.

![Selection → 1 · 0 · 1 → Top left = 1 · Space → 0 · 0 · 0 → FALSE · Key 1 → 1 · 1 · 1 → TRUE](./assets/diagram.svg)

4. Press Space to set every box to the opposite of the top-left box. In a mixed range this produces one uniform state.

5. Use `=IF(B2,C2,0)` to include a value only when B2 is checked. Count selected boxes with `=COUNTIF(B2:B20,TRUE)`.
