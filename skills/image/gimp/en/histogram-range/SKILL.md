---
name: gimp-histogram-range
title: "Histogram channels and range statistics"
description: "Measure clipping and compare distributions inside a selection."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Histogram", "Distribution", "Range count", "Log scale", "Workspace"]
sources:
  - title: "GIMP 3.0 — Histogram Dialog"
    url: "https://docs.gimp.org/3.0/en/gimp-histogram-dialog.html"
  - title: "GIMP 3.0 — Histogram"
    url: "https://docs.gimp.org/3.0/en/gimp-colors-info-histogram.html"
---

# Histogram channels and range statistics

The histogram counts pixels by intensity. A narrow bin range measures how much of a layer falls between two levels.

`Windows > Dockable Dialogs > Histogram`

1. Select one layer. Make a selection first to restrict the statistics to a region.
2. Compare **Value** with individual red, green and blue channels. A single channel can reach its endpoint while others retain detail.
3. Drag across the plot to set the interval. Compare the count in that interval with the total number of pixels.

![Distribution · Range count · Log scale](./assets/diagram.svg)

4. Inspect the first and last bins separately for clipped blacks and whites. A peak alone may also represent a deliberately flat fill.
5. Switch to a logarithmic vertical scale to reveal low counts beside tall peaks. This changes the graph only.
