---
name: numbers-radar
title: "Radar grids, radial lines and series outlines"
description: "Map categories to spokes and compare overlapping profiles with fills and strokes."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Radar Chart", "Grid Shape", "Radial Lines"]
sources:
  - title: "Add column, bar, line, area, pie, donut, and radar charts in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/tan727160fa/mac"
  - title: "Change the look of bars, wedges, and more in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/tand0842863c/mac"
  - title: "Add a legend, gridlines, and other markings in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/add-a-legend-gridlines-and-other-markings-tan7b4b0c56/mac"
---

# Radar grids, radial lines and series outlines

Map categories to spokes and compare overlapping profiles with fills and strokes.

1. Choose a radar chart from **Chart > 2D** in the toolbar. Click **Add Chart Data**, select category labels and comparable numeric series, then click **Done**.

2. Each category occupies a spoke. Keep the category order consistent across series and convert unlike units to a shared scale before comparing distances from the center.

3. Open `Format > Chart > Radar Chart > Grid Shape`. Choose straight segments for polygon rings or curved segments for circular rings.

![Categories → A B C D E → 5 spokes · Series 1 → 4 2 5 3 2 → Fill · Series 2 → 2 4 3 2 5 → Stroke](./assets/diagram.svg)

4. Under **Style** choose fill, stroke or both for all series. Choose outlines when filled regions obscure each other. Use **Series > Data Symbols** to distinguish vertices.

5. In `Format > Axis > Category` adjust **Radial Lines** and **Extend Radial Lines**. The value-axis grid controls set the spacing of the rings.
