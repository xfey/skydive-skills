---
name: excel-overnight-timesheet
title: "Elapsed time with MOD and cumulative [h]:mm formats"
description: "Calculate midnight crossings, display totals above 24 hours and convert day fractions into decimal hours."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [elapsed time, MOD, elapsed hours, decimal hours]
sources:
  - title: "Add or subtract time in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/add-or-subtract-time-in-excel"
  - title: "Time Sheet Calculator in Excel - Made Simple"
    url: "https://www.excel-easy.com/examples/time-sheet.html"
  - title: "Calculate hours between two times - Excel formula | Exceljet"
    url: "https://exceljet.net/formulas/calculate-hours-between-two-times"
  - title: "Excel 日期和时间基础 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-date-and-time-basics/"
  - title: "Review guidelines for customizing a number format | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/review-guidelines-for-customizing-a-number-format"
---

# Elapsed time with MOD and cumulative [h]:mm formats

Excel stores time as a fraction of one day. For intervals shorter than 24 hours use clock times in A2 and B2 and a deduction such as `0:30` in C2.

1. Enter `=IF(COUNT(A2:B2)<2,"",MOD(B2-A2,1)-C2)` in D2. MOD wraps negative clock differences at one day.

2. Fill D2:D8. With 22:00 and 06:00 the wrapped difference is 8:00. Subtracting 0:30 gives 7:30. Equal clock times yield zero before any deduction.
3. In D9 enter `=SUM(D2:D8)`. Select D2:D9 and press Cmd+1 (Windows Ctrl+1). Set `Number > Custom > Type` to `[h]:mm`.

![Elapsed hours keep complete days while clock hours wrap](./assets/overnight-timesheet.svg)

4. Use `=D9*24` with **Number** format in E9 for decimal hours. Multiply by 1440 for total minutes or 86400 for seconds.

5. For full date-time values use `=B2-A2-C2`. MOD would discard whole days from longer spans.
