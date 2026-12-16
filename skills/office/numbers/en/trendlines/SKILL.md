---
name: numbers-trendlines
title: "Trendline equations and R²"
description: "Display a fitted relationship and interpret fit quality on a selected series."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Trendlines", "Show Equation", "R²", "Linear Fit"]
sources:
  - title: "Add a legend, gridlines, and other markings in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/add-a-legend-gridlines-and-other-markings-tan7b4b0c56/mac"
  - title: "Add scatter and bubble charts in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/tanfe5f394b/mac"
---

# Trendline equations and R²

Display a fitted relationship and interpret fit quality on a selected series.

1. Choose a bar, column, line, area, scatter or bubble chart. Open `Format > Series > Trendlines` and select a trendline type.

2. For unevenly spaced numeric X values use a scatter series. Start with a linear fit when the change in Y per unit of X is approximately constant.

3. Select **Show Equation** and **Show R² Value**. In `y = 2x + 1` the slope is 2 and the intercept is 1. R² near 1 indicates a close fit to these observations.

![Samples → X · Y → 1,3 · 2,5 · 3,7 · Linear → y = 2x + 1 → Slope = 2 · Fit → R² = 1 → Exact](./assets/diagram.svg)

4. Use **Name** to label the trendlines. Click a line until white endpoints appear, then set **Stroke** and **Shadow** so the fit is distinguishable from the measured series.

5. Select the line and choose `Trendline Options > None` to remove the fit while retaining the measured points and their references.
