---
name: excel-groupby-pivotby-sales
title: "GROUPBY and PIVOTBY dynamic summaries and cross-tabs"
description: "Set field headers, sort direction, filter arrays and total depth in spill formulas."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [GROUPBY, PIVOTBY, dynamic arrays, cross-tab]
sources:
  - title: "GROUPBY function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/groupby-function"
  - title: "PIVOTBY function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/pivotby-function"
  - title: "Excel GROUPBY function | Exceljet"
    url: "https://exceljet.net/functions/groupby-function"
  - title: "Dynamic array formulas and spilled array behavior | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/dynamic-array-formulas-and-spilled-array-behavior"
---

# GROUPBY and PIVOTBY dynamic summaries and cross-tabs

GROUPBY groups on one axis. PIVOTBY adds a column axis. Both recalculate when inputs change. In Microsoft 365 use table **DataSet** with Group, Type and Amount fields.

1. To define the source, select the data and choose `Insert > Table`. Name it **DataSet** on **Table Design** (**Table** on Mac). Outside the table, enter Group and Total in E1:F1.

2. In E2 enter `=GROUPBY(DataSet[Group],DataSet[Amount],SUM,0,0,-2)`. The zeros mean no source headers and no totals. `-2` sorts by the second output column descending.
3. For a conditional result, pass `DataSet[Type]="X"` as the seventh argument after `-2`. This filter array must have one Boolean per source row.

![Row totals agree across both aggregation functions](./assets/groupby-pivotby-sales.svg)

4. In H2 use `=PIVOTBY(DataSet[Group],DataSet[Type],DataSet[Amount],SUM,0,1,,1)`. The two ones request row and column grand totals.

5. Leave the seventh PIVOTBY argument empty for default row order. A new type expands the output horizontally. Clear obstructing cells if `#SPILL!` appears.
