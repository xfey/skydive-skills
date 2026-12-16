---
name: excel-pivot-year-over-year
title: "PivotTable Difference From and % Difference From for year-over-year comparisons"
description: "Set the base field and previous item to compare corresponding periods and handle missing or zero baselines."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [PivotTable, YoY, Difference From, previous year]
sources:
  - title: "Show different calculations in PivotTable value fields | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/show-different-calculations-in-pivottable-value-fields"
---

# PivotTable Difference From and % Difference From for year-over-year comparisons

Year-over-year calculations require the same period on each row. For a date in A2, fill **Year** `=YEAR(A2)` and **MonthNo** `=MONTH(A2)` down the source range.

1. Create a PivotTable with `Insert > PivotTable`. Drag MonthNo to **Rows**, Year to **Columns**, then Amount three times to **Values** as sums.

2. Sort years ascending. Keep both years visible and put **∑ Values** under Year.
3. Right-click the second series and choose `Show Values As > Difference From`. Select **Year** as **Base field** and **(previous)** as **Base item**.

![Compare each month with the same month last year](./assets/pivot-year-over-year.svg)

4. Use **% Difference From** with the same base for the third copy. On Mac look under **More Options**. Use **Number Format** in **Value Field Settings** for percentage precision.

5. The first year has no comparison. A zero base makes the rate undefined. If years have gaps, check the actual year labels before reporting a YoY rate.
