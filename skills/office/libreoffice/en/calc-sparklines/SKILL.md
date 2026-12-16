---
name: libreoffice-calc-sparklines
title: "Sparkline groups and axis scales"
description: "Plot in-cell trends and compare rows using a common scale."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Sparklines", "Markers", "Axis Scale"]
sources:
  - title: "Sparklines"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/sparklines.html"
---

# Sparkline groups and axis scales

Choose `Insert > Sparkline` and enter a rectangular source range and a destination range.

1. For one chart per row, use a single output column with the same number of rows. Selecting one output cell plots one series.

2. Use lines for changes, columns for magnitude or stacked win/loss marks for sign. Configure empty values as gaps or zeros where appropriate.

![Input · Output · Scale](./assets/calc-sparklines.svg)

3. Set marker colors for extremes, first and last values or negative points. These settings apply to the sparkline group.

4. Use a shared group minimum and maximum for direct comparisons. Individual scales emphasize movement within each row.

5. To change a single series, right-click the sparkline and edit its data range. Group-level formatting stays shared.
