---
name: excel-filter-ranked-orders
title: "FILTER, SORTBY and TAKE for multi-key top-N results"
description: "Combine Boolean filters, define tie-breaking keys and limit the number of returned rows."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [FILTER, SORTBY, TAKE, top N, spill range]
sources:
  - title: "FILTER function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/filter-function"
  - title: "SORTBY function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/sortby-function"
  - title: "TAKE function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/take-function"
  - title: "Excel FILTER function | Exceljet"
    url: "https://exceljet.net/functions/filter-function"
  - title: "Dynamic array formulas and spilled array behavior | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/dynamic-array-formulas-and-spilled-array-behavior"
---

# FILTER, SORTBY and TAKE for multi-key top-N results

In Microsoft 365, FILTER selects rows, SORTBY orders the reduced array and TAKE caps its height. Use a table **DataSet** with ID, Group, Status and Amount. H1 holds the group criterion.

1. Copy just the four headers to G3:J3. Leave G4:J8 empty for the formula.

2. Test `=FILTER(DataSet,(DataSet[Group]=H1)*(DataSet[Status]="Open"),"None")` in G4. Multiplication requires both tests to pass.
3. For the ranked version replace G4 with `=LET(ok,(DataSet[Group]=H1)*(DataSet[Status]="Open"),IF(SUM(ok)=0,"None",LET(x,FILTER(DataSet,ok),TAKE(SORTBY(x,CHOOSECOLS(x,4),-1,CHOOSECOLS(x,1),1),5))))`.

![The second sort key breaks ties in the first](./assets/filter-ranked-orders.svg)

4. The zero test bypasses sorting an empty result. Both sort keys come from the filtered rows, so their heights agree.

5. Replace 5 with `H2` to control the row count. Positive values take the first rows, negative values take the last rows, and zero returns `#CALC!`. Clear any cells blocking the spill.
