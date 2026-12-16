---
name: excel-reconcile-list-counts
title: "Two-list reconciliation with UNIQUE, VSTACK and COUNTIF"
description: "Build a union of keys and filter count differences, including repeated keys present in both lists."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [UNIQUE, VSTACK, COUNTIF, reconciliation, duplicate counts]
sources:
  - title: "UNIQUE function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/unique-function"
  - title: "VSTACK function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/vstack-function"
  - title: "COUNTIFS function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/countifs-function"
  - title: "Excel 使用公式提取不重复数据 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-formula-extract-unique-values/"
  - title: "Dynamic array formulas and spilled array behavior | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/dynamic-array-formulas-and-spilled-array-behavior"
---

# Two-list reconciliation with UNIQUE, VSTACK and COUNTIF

Count repeated keys before comparing two lists. Use A2:A500 and B2:B500 for alphanumeric text identifiers. Keep the same data type on both sides.

1. In D2 enter `=LET(ids,VSTACK(A2:A500,B2:B500),SORT(UNIQUE(FILTER(ids,ids<>""))))`. Leave room for the union below.

2. In E2 use `=COUNTIF(A2:A500,D2#)`. In F2 use `=COUNTIF(B2:B500,D2#)`. Each returns one count per distinct ID.
3. In G2 enter `=E2#-F2#`. Positive differences indicate more occurrences in A and negative differences more in B.

![Compare counts even when the ID exists on both sides](./assets/reconcile-list-counts.svg)

4. Extract exceptions in I2 with `=FILTER(HSTACK(D2#,E2#,F2#,G2#),G2#<>0,"Balanced")`. Leave I:L free of other data.

5. A zero gap means both counts match. COUNTIF ignores case. Edit the formula at the spill origin only, and use `Data > Refresh All` first if the lists come from external queries.
