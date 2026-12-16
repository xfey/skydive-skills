---
name: libreoffice-calc-chart-series
title: "Chart series, XY axes and scaling"
description: "Map separate X and Y values and set numeric axis bounds."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Chart Wizard", "XY Scatter", "Axis Scale"]
sources:
  - title: "Chart Wizard - Data Series"
    url: "https://help.libreoffice.org/latest/en-US/text/schart/01/wiz_data_series.html"
  - title: "Chart Type XY"
    url: "https://help.libreoffice.org/latest/en-US/text/schart/01/type_xy.html"
  - title: "Scale"
    url: "https://help.libreoffice.org/latest/en-US/text/schart/01/05040201.html"
---

# Chart series, XY axes and scaling

Select data and choose `Insert > Chart`. Use an XY scatter chart for numeric positions along both axes.

1. Line charts space categories evenly. XY charts preserve unequal distances between numeric X values.

2. In the data series step select a series, then assign ranges for its name, X values and Y values. Pair equal numbers of observations.

![X values · Y values · XY axis](./assets/calc-chart-series.svg)

3. Add another series for a different X range. Reorder series to adjust legend order and drawing order.

4. Double-click the chart, then the numeric axis. On the scale tab disable automatic bounds to specify minimum, maximum or major interval.
