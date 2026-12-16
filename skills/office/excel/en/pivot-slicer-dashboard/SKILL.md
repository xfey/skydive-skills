---
name: excel-pivot-slicer-dashboard
title: "Compare profit by region and product with one slicer"
description: "Connect two PivotTables to a single channel slicer and calculate profit from revenue and cost."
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

# Compare profit by region and product with one slicer

Start with one row per sale. Use **Region, Product, Quarter, Channel, Revenue, Cost** as headers and numeric amounts in the last two columns.

1. Click in the source, choose `Insert > PivotTable` and place it on a **New Worksheet**. On Windows leave **Add this data to the Data Model** clear. Classic calculated fields require a non-OLAP source.
2. In **PivotTable Fields**, drag **Region** to **Rows**, **Quarter** to **Columns**, **Revenue** to **Values** and **Product** to **Filters**. If revenue shows a count, correct text amounts, refresh and choose `Value Field Settings > Summarize Values By > Sum`.

![The four field areas with Product above the region-by-quarter grid](./assets/fields.svg)

3. Choose `PivotTable Analyze > Fields, Items, & Sets > Calculated Field`. Name it **Profit**, replace `=0` with `=Revenue-Cost` and click **Add**, then **OK**. Excel subtracts the two sums for each group. Remove Revenue from **Values** to show only profit.
4. With all products selected, copy the whole PivotTable to a blank area to its right. In the copy, remove Region and move Product from **Filters** to **Rows**. Copying keeps both reports on the same PivotTable cache.
5. Click the first report, choose `Insert > Slicer` and check **Channel**. Select the slicer, open `Slicer > Report Connections` and check both reports. **Online** now filters both grids. **Clear Filter** restores all channels.

![One Online selection filters the two profit reports to the same total](./assets/linked.svg)
