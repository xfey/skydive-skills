---
name: excel-pivot-timeline-kpi
title: "PivotTable Timeline filters and GETPIVOTDATA references"
description: "Filter a continuous date range and retrieve visible values by field and item instead of worksheet position."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [PivotTable, Timeline, GETPIVOTDATA, dashboard]
sources:
  - title: "Create a PivotTable timeline to filter dates | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/create-a-pivottable-timeline-to-filter-dates"
  - title: "GETPIVOTDATA function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/getpivotdata-function"
  - title: "GETPIVOTDATA function in Excel - Made Simple"
    url: "https://www.excel-easy.com/examples/getpivotdata.html"
---

# PivotTable Timeline filters and GETPIVOTDATA references

A Timeline filters a date field. GETPIVOTDATA reads the filtered aggregate by field and item. Use `Insert > PivotTable` at A3 with Date, Group and Amount. Place Group in **Rows** and sum Amount in **Values**.

1. Click inside the PivotTable and choose `PivotTable Analyze > Insert Timeline`. Check Date and confirm.

2. Switch the level to **Months**. Drag from January through March. Resize the interval with either handle.
3. Enter **A** in H2. In H3 type `=`, click the total for A and press Return. If Excel inserts an address, enable `PivotTable Analyze > Options ▾ > Generate GetPivotData` or type the formula directly.

![Only the selected months feed H3](./assets/timeline.svg)

4. Replace just the item with H2, as in `=GETPIVOTDATA("Amount",$A$3,"Group",H2)`. Keep the generated field captions and the anchor inside the PivotTable.

5. A filtered-out item can return `#REF!`. Choose **Clear Filter** on the Timeline to distinguish a hidden item from a broken field or anchor reference.

![GETPIVOTDATA totals reflect the active date range](./assets/pivot-timeline-kpi.svg)
