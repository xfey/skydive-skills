---
name: wps-office-sheets-pivot-chart
title: "PivotChart axes, series and filters"
description: "Map categories and series and control the chart through its linked PivotTable."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "PivotChart", "Axis", "Series", "Filter"]
sources:
  - title: "Use pivot chart to create a dynamic chart"
    url: "https://www.wps.com/academy/use-pivot-chart-to-create-a-dynamic-chart/1864040/"
  - title: "Quickly create dynamic charts with the slicer"
    url: "https://www.wps.com/academy/quickly-create-dynamic-charts-with-the-slicer/1861770/"
  - title: "数据透视图做动态图表-WPS学堂"
    url: "https://www.wps.cn/learning/course/detail/id/524.html"
---

# PivotChart axes, series and filters

In desktop Spreadsheets click inside the source and select `Insert > PivotChart > New Worksheet`. The Windows command creates a PivotTable alongside the chart. On Mac use the dedicated PivotChart command where present.

1. Select the chart to open **PivotChart Areas**. Drag the measure into **Values**. Sum adds the source amounts for each category, while Count measures populated records.

2. Put a date field on **Axis (Category)** and a grouping field in **Legend (Series)**. A clustered column chart now draws a cluster per date and a column per group.

![Axis · Series · Filter](./assets/sheets-pivot-chart.svg)

3. Moving a field from **Legend** to **Filters** combines the series into a filtered total. Keep the field in the legend to compare groups side by side.

4. Filter the corresponding pivot field or insert a slicer from the analysis tab. Clear its selection to restore all items. Refresh the underlying pivot after changes to the source rows.
