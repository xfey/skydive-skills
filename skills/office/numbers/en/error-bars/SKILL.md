---
name: numbers-error-bars
title: "Error bars on independent axes"
description: "Specify uncertainty direction and distinguish a constant interval from proportional variation."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Error Bars", "X Axis", "Y Axis", "Auto-Fit"]
sources:
  - title: "Add a legend, gridlines, and other markings in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/add-a-legend-gridlines-and-other-markings-tan7b4b0c56/mac"
  - title: "Add scatter and bubble charts in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/tanfe5f394b/mac"
---

# Error bars on independent axes

Specify uncertainty direction and distinguish a constant interval from proportional variation.

1. Click the chart, open `Format > Series > Error Bars` and choose a direction. Use both sides for symmetric limits or a single side for a one-sided interval.

2. On scatter and bubble charts use **X Axis Error Bars** and **Y Axis Error Bars** separately. A Y-only interval leaves horizontal positions unmarked.

3. Use the second pop-up to choose how errors are calculated. At 50, a fixed value of 2 spans 48 to 52, while 10% spans 45 to 55 when shown both ways.

![Value → Y = 50 → Center · Fixed → ± 2 → 48 – 52 · Percent → ± 10% → 45 – 55](./assets/diagram.svg)

4. Click an error bar until white dots appear at its ends. Styling now applies to the error bars of that series. Select another series separately to change its appearance.

5. **Auto-Fit** suppresses some bars to prevent overlap. Deselect it to show every bar. Choose **None** in the error bar menu to remove them.
