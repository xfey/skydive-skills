---
name: excel-pivotchart-top-products
title: "PivotChart ranking with Top 10 value filters"
description: "Rank aggregated items by a value field and update the chart with report filters."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [PivotChart, Top 10, Value Filters, ranking]
sources:
  - title: "Create a PivotChart | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/get-started/create-a-pivotchart"
  - title: "Filter data in a PivotTable | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/get-started/filter-data-in-a-pivottable"
  - title: "Excel 数据透视表教程：数据透视表 4 个区域及其变化规律 - 懒人Excel"
    url: "https://www.lanrenexcel.com/pivot-table-tutorial-4-area/"
---

# PivotChart ranking with Top 10 value filters

A PivotTable value filter ranks aggregated items within the current report filter. Use Group, Item and Amount fields. Multiple rows for a single item contribute to one ranked total.

1. Choose `Insert > PivotTable`. Put Item in **Rows**, Group in **Filters** and Amount in **Values**. Confirm it uses **Sum**.

2. Open the item field dropdown and choose `Value Filters > Top 10`. On Mac right-click an item and use `Filter > Top 10`.
3. Set **Top**, **5**, **Items**, **by Sum of Amount**. Right-click an aggregated value and choose `Sort > Sort Largest to Smallest`.

![Top five items in descending order of aggregated values](./assets/pivotchart-top-products.svg)

4. Click in the PivotTable. On Windows choose `PivotTable Analyze > PivotChart > Column > Clustered Column`. On Mac insert a clustered column chart directly from the selected PivotTable.

5. Change Group above the PivotTable. The chart reranks within the selected group. Ties at fifth place can show extra items.
