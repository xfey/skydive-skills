---
name: excel-gantt-stacked-bars
title: "Gantt charts with stacked bars and a hidden start series"
description: "Use dates as offsets, reverse the category order and set the date axis minimum."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Gantt chart, stacked bar, dates, axis minimum]
sources:
  - title: "Present your data in a Gantt chart in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/present-your-data-in-a-gantt-chart-in-excel"
  - title: "Gantt Chart in Excel - Made Simple"
    url: "https://www.excel-easy.com/examples/gantt-chart.html"
---

# Gantt charts with stacked bars and a hidden start series

A stacked bar places the Duration series after the Start series. Hiding Start preserves the date offset. Use columns A:D for Task, Start, Duration and Finish, with dates in B and D.

1. In C2 use `=D2-B2+1` when both dates count or `=D2-B2` when Finish is exclusive. Fill down and apply **Number** with zero decimals.

2. Select A:C for the populated rows. Choose `Insert > Insert Column or Bar Chart > 2-D Bar > Stacked Bar`. Use `Chart Design > Switch Row/Column` if tasks appear in the legend.
3. Right-click the **Start** series. In `Format Data Series > Fill & Line` choose **No fill** and **No line**. Keep the series in place.

![Only the duration series remains visible](./assets/gantt-stacked-bars.svg)

4. Right-click the task axis and select `Format Axis > Categories in reverse order` to put the first task at the top.

5. In a spare cell use `=MIN(B2:B10)` for nine tasks and format it as **General**. Copy that serial into the horizontal axis **Bounds > Minimum**. Set the axis number format to `d mmm`.
