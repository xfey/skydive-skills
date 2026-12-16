---
name: excel-pivot-report-filter-pages
title: "PivotTable worksheets with Show Report Filter Pages"
description: "Generate a sheet for each report filter item and distinguish refreshing data from creating new sheets."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [PivotTable, Show Report Filter Pages, split worksheets]
sources:
  - title: "Filter data in a PivotTable | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/get-started/filter-data-in-a-pivottable"
  - title: "Excel 数据透视表教程：数据透视表 4 个区域及其变化规律 - 懒人Excel"
    url: "https://www.lanrenexcel.com/pivot-table-tutorial-4-area/"
---

# PivotTable worksheets with Show Report Filter Pages

**Show Report Filter Pages** creates a separate PivotTable for each item of a report filter. Use a regular PivotTable with short, distinct item labels suitable for worksheet names.

1. Put **Group** in **Filters**, **Item** in **Rows**, **Quarter** in **Columns** and **Amount** in **Values** as a sum.

2. Set Group to **(All)** and clear unrelated filters. In **Value Field Settings > Number Format** set the currency or precision once.
3. Click inside the PivotTable and choose `PivotTable Analyze > Options ▾ > Show Report Filter Pages`. Select Group and confirm.

![Each sheet opens on a different filter item](./assets/pivot-report-filter-pages.svg)

4. Excel creates one sheet per item with the corresponding Group selected. If the command is disabled, check that Group is in **Filters** and the source is non-OLAP.

5. Use `Data > Refresh All` for updated values. New groups need new pages. These sheets share source data and filters can be changed, so they do not isolate access.
