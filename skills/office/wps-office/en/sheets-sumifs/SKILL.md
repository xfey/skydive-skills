---
name: wps-office-sheets-sumifs
title: "SUMIFS criteria pairs and date bounds"
description: "Align ranges and build inclusive or exclusive comparisons with cell values."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "SUMIFS", "Date range", "Criteria"]
sources:
  - title: "Use SUMIFS function with multiple criteria"
    url: "https://www.wps.com/academy/use-sumifs-function-with-multiple-criteria/1861462/"
  - title: "巧用SUMIFS函数 多条件求和-WPS学堂"
    url: "https://www.wps.cn/learning/course/detail/id/150.html"
---

# SUMIFS criteria pairs and date bounds

Click **Insert Function** in Spreadsheets, search `SUMIFS` and open its argument dialog. The first range contains numbers to add.

1. Pair each criteria range with one test. `=SUMIFS(C2:C99,A2:A99,E2,B2:B99,">0")` adds C only where A equals E2 and B is positive.

2. Use equal-sized ranges beginning on the same record. Mixing whole columns and shorter blocks can produce an error.

![Lower bound · Upper bound · SUMIFS](./assets/sheets-sumifs.svg)

3. For timestamps in A, use `=SUMIFS(C2:C99,A2:A99,">="&E2,A2:A99,"<"&F2)`. Enter the next period’s first day in F2 to include all times on the last day.

4. When copying down, lock the source blocks with dollar signs and leave the period cells relative. Text dates need conversion to real date values.
