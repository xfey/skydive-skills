---
name: excel-secondary-axis-combo
title: "Plot revenue and margin on a dual-axis combo chart"
description: "Pair clustered columns with a margin line, then set independent currency and percentage scales."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [combo chart, secondary axis, clustered column, margin, axis bounds]
sources:
  - title: "Add or remove a secondary axis in a chart in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/office/excelexp/add-or-remove-a-secondary-axis-in-a-chart-in-excel"
  - title: "Change the chart type of an existing chart | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/change-the-chart-type-of-an-existing-chart"
  - title: "Change the scale of the vertical (value) axis in a chart | Microsoft Support"
    url: "https://support.microsoft.com/en-us/office/change-the-scale-of-the-vertical-value-axis-in-a-chart"
---

# Plot revenue and margin on a dual-axis combo chart

Use **A1:D5** for Month, Revenue, Cost and Margin. Enter `=IF(B2=0,NA(),(B2-C2)/B2)` in **D2**, fill down and format as **Percentage**. For this example revenue peaks at 90,000 and margin at 32%.

1. Select **A1:B5**, then hold **Cmd** (Windows **Ctrl**) and select **D1:D5**. In `Insert > Charts` create a **Clustered Column** chart. The margin series is tiny on the revenue scale.
2. Choose `Chart Design > Change Chart Type > Combo`. On Windows set Revenue to **Clustered Column**, Margin to **Line** and tick **Secondary Axis** only for Margin. On Mac choose the **Column–Line** combination, then right-click the line and choose `Format Data Series > Series Options > Secondary Axis`.

![Revenue columns read against the left scale and the margin line against the right](./assets/chart.svg)

3. Right-click each vertical axis, choose `Format Axis > Axis Options` and set **Bounds** and **Units**. On the left use **0–100000**, major **25000**. On the right use **0–0.4**, major **0.1**. Under **Number**, choose **Percentage** with zero decimals on the right.
4. Use `Chart Design > Add Chart Element > Axis Titles` to label both vertical axes. Match title colors to the series and keep only primary horizontal gridlines. Return bounds to **Auto** when the next period exceeds the fixed scale.

![The same gridline means 50,000 on the left and 20 percent on the right](./assets/scales.svg)
