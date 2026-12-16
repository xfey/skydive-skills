---
name: excel-power-pivot-margin-measure
title: "Power Pivot DAX measures for ratios of totals"
description: "Use SUM and DIVIDE to recalculate ratios for subtotals, grand totals and filtered contexts."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [windows]
tags: [Power Pivot, DAX, measures, DIVIDE, ratio of totals]
sources:
  - title: "Measures in Power Pivot | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/measures-in-power-pivot"
  - title: "Create a Measure in Power Pivot | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/create-a-measure-in-power-pivot"
  - title: "Start the Power Pivot add-in for Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/start-the-power-pivot-add-in-for-excel"
---

# Power Pivot DAX measures for ratios of totals

A measure is evaluated in each cell's filter context. Power Pivot authoring requires Excel for Windows. On Mac, calculate a ratio from two visible PivotTable totals in a worksheet formula.

1. If needed enable **Microsoft Power Pivot for Excel** through `File > Options > Add-ins > Manage: COM Add-ins > Go`.

2. Select an Excel table named **DataSet** with Group, Base and Offset columns. Choose `Power Pivot > Add to Data Model` and return to Excel.
3. Open `Power Pivot > Measures > New Measure`. Select DataSet and name the measure **Ratio**.

![The total divides aggregated values and yields 14%](./assets/power-pivot-margin-measure.svg)

4. In **Formula** enter `=DIVIDE(SUM(DataSet[Base])-SUM(DataSet[Offset]),SUM(DataSet[Base]))`. Set **Percentage** as the format. DIVIDE returns blank for zero denominators unless a third argument is supplied.

5. Use `Insert > PivotTable ▾ > From Data Model`. Place Group in **Rows** and Ratio in **Values**. The total recalculates within the current filters.
