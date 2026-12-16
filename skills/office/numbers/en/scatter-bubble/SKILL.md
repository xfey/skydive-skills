---
name: numbers-scatter-bubble
title: "Scatter pairs, shared X values and bubble size"
description: "Assign numeric coordinates independently from a third magnitude dimension."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Scatter", "Bubble", "Share X Values", "Data Symbols"]
sources:
  - title: "Add scatter and bubble charts in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/tanfe5f394b/mac"
  - title: "Change the look of bars, wedges, and more in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/tand0842863c/mac"
  - title: "Change the look of chart text and labels in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/change-the-look-of-chart-text-and-labels-tand8f630b4b/16.0/mac/1.0"
---

# Scatter pairs, shared X values and bubble size

Assign numeric coordinates independently from a third magnitude dimension.

1. Click **Chart > 2D Charts** in the toolbar and choose a scatter or bubble chart. Click **Add Chart Data**. For scatter, select numeric X values first, then Y values.

2. Use the bottom menu’s **Share X Values** when several Y series have identical X coordinates. One X column can serve all of them.

3. Clear the checkmark for independent observations and select a separate X, Y pair for each series. X spacing follows numerical distance even when table rows are evenly spaced.

![Scatter → X · Y → 2 · 6 · Shared X → X · Y₁ · Y₂ → 2 · 6 · 4 · Bubble → X · Y · Z → 2 · 6 · 9](./assets/diagram.svg)

4. For bubbles select X, Y, then size Z. Changing only Z changes the bubble’s size while retaining its center. With a shared X supply a Y and size column per series.

5. Click **Done**. Reopen **Edit Data References** to correct pairings. On a scatter series use `Format > Series > Data Symbols` to distinguish overlapping series.
