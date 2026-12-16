---
name: excel-scan-running-balance
title: "SCAN and LAMBDA for cumulative arrays and threshold detection"
description: "Supply an initial value, carry the result between rows and use XLOOKUP to locate the first threshold crossing."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [SCAN, LAMBDA, accumulator, threshold]
sources:
  - title: "SCAN function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/scan-function"
  - title: "Excel SCAN function | Exceljet"
    url: "https://exceljet.net/functions/scan-function"
---

# SCAN and LAMBDA for cumulative arrays and threshold detection

SCAN returns a value for each input. The LAMBDA arguments are the accumulator and the current item. Use a table named **DataSet** with Date, Sequence and Change fields.

1. Use `Data > Sort` on Date oldest first. Choose **Add Level** and sort Sequence ascending to order same-day rows.

2. Enter 100 in F1. In E2 alongside the first data row use `=SCAN($F$1,DataSet[Change],LAMBDA(b,v,b+v))` outside the table.
3. The first result is the initial value plus the first change. For a running maximum replace `b+v` with `MAX(b,v)`. REDUCE returns only the final accumulator.

![The first negative cumulative result supplies the lookup position](./assets/scan-running-balance.svg)

4. In G2 enter `=XLOOKUP(TRUE,E2#<0,DataSet[Date],"No match")`. Format G2 as a date with Cmd+1 (Windows Ctrl+1).

5. Use `=MIN(F1,E2#)` for the minimum including the initial value. Worksheet filters do not exclude hidden rows from SCAN.
