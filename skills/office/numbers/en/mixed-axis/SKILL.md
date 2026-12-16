---
name: numbers-mixed-axis
title: "Mixed and two-axis charts"
description: "Combine columns and lines and separate series whose units require independent scales."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Mixed Chart", "2-Axis", "Series", "Axis Scale"]
sources:
  - title: "Change a chart’s type in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/change-a-charts-type-tane43b4e3z/mac"
  - title: "Change the look of bars, wedges, and more in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/tand0842863c/mac"
  - title: "Add a legend, gridlines, and other markings in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/add-a-legend-gridlines-and-other-markings-tan7b4b0c56/mac"
---

# Mixed and two-axis charts

Combine columns and lines and separate series whose units require independent scales.

1. Select one category column and two numeric series. Insert a 2D chart, then use `Format > Chart > Chart Type` at the bottom of the sidebar to choose a mixed or two-axis chart.

2. Use a mixed chart for a common value scale with distinct marks. Select a data series and use its **Series** controls to display it as columns or a line.

3. Choose a two-axis chart when quantities and percentages share categories. Select each series and identify its value axis before setting its number format.

![Category → A · B · C → Shared X · Columns → 200 · 400 · 300 → Left axis · Line → 2% · 5% · 4% → Right axis](./assets/diagram.svg)

4. In `Format > Axis` select the left and right value axes in turn. Give each its own scale and axis name. A line crossing a column then compares positions on different scales.

5. Two-axis charts do not offer reference lines. To plot a constant threshold, add a column repeating the threshold and plot it as a line on the relevant scale.
