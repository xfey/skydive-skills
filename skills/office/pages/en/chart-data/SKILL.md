---
name: pages-chart-data
title: "Chart series, shared X values and reference lines"
description: "Control the embedded data grid and distinguish paired observations from category series."
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Edit Chart Data", "Share X Values", "Reference Lines", "Trendlines"]
sources:
  - title: "Add or delete a chart in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/add-or-delete-a-chart-tanb07e899b3/14.3/mac/1.0"
  - title: "Modify chart data in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/modify-chart-data-tana5ac9c5ea/15.4/mac/1.0"
  - title: "Add a legend, gridlines, and other markings in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/add-a-legend-gridlines-and-other-markings-tan8ba5fdcfa/16.0/mac/1.0"
---

# Chart series, shared X values and reference lines

Control the embedded data grid and distinguish paired observations from category series.

1. Use the toolbar’s `Insert Chart > 2D Charts`. Select the chart, click **Edit Chart Data** and replace sample labels and values in its own data editor.

2. The upper-right row and column buttons switch which dimension becomes a series. Enter data in the next empty row or column to add a series. Check the legend for the resulting names.

3. Scatter points take X and Y coordinates. Enable **Share X Values** for several Y series measured at identical X positions. Clear it for a separate X and Y pair per series.

![Categories — Rows or columns · Scatter — X and Y · Bubble — X, Y and size](./assets/diagram.svg)

4. A bubble chart needs a third value for bubble size. Changing that value changes magnitude without moving the bubble’s center.

5. On a supported chart open `Format > Axis > Value > Reference Lines`. Add up to five benchmarks such as mean or median. For a fitted curve use **Series > Trendlines** and optionally display the equation and R².
