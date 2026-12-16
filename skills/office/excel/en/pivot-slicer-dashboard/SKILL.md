---
name: excel-pivot-slicer-dashboard
title: "PivotTable calculated fields and slicer report connections"
description: "Create a calculated field and link a slicer to PivotTables that share a cache."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [PivotTable, slicer, calculated field, Report Connections, dashboard]
sources:
  - title: "Calculate values in a PivotTable | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/calculate-values-in-a-pivottable"
  - title: "Use slicers to filter data | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/get-started/use-slicers-to-filter-data"
  - title: "How to Create an Excel PivotChart with a Slicer | Leila Gharani"
    url: "https://www.xelplus.com/pivot-slicer-excel/"
---

# PivotTable calculated fields and slicer report connections

A standard PivotTable calculates a field from aggregated source fields. A slicer can filter multiple PivotTables when they share a cache. Sample fields are Group, Type, Quarter, Flag, Base and Offset.

1. Click in the source, choose `Insert > PivotTable` and place it on a **New Worksheet**. On Windows leave **Add this data to the Data Model** clear. Classic calculated fields require a non-OLAP source.
2. In **PivotTable Fields**, drag **Group** to **Rows**, **Quarter** to **Columns**, **Base** to **Values** and **Type** to **Filters**. If the field shows a count, convert text values to numbers, refresh and choose `Value Field Settings > Summarize Values By > Sum`.

![Row, column, filter and value fields in the original layout](./assets/fields.svg)

3. Choose `PivotTable Analyze > Fields, Items, & Sets > Calculated Field`. Name it **Delta**, replace `=0` with `=Base-Offset` and click **Add**, then **OK**. Excel subtracts the two sums for each group. Remove Base from **Values** to show only the difference.
4. With all items selected, copy the whole PivotTable to a blank area to its right. In the copy, remove Group and move Type from **Filters** to **Rows**. Copying keeps both reports on the same PivotTable cache.
5. Choose `Insert > Slicer` and select **Flag**. Open `Slicer > Report Connections` and check both PivotTables. If one is absent, check the source and cache. **Clear Filter** removes the slicer selection.

![One slicer controls two layouts with identical totals](./assets/linked.svg)
