---
name: excel-monthly-calendar-grid
title: "SEQUENCE and WEEKDAY for dynamic calendar grids"
description: "Calculate the start of a week and apply formula rules across a six-week spill range."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [SEQUENCE, WEEKDAY, calendar, conditional formatting]
sources:
  - title: "SEQUENCE function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/sequence-function"
  - title: "WEEKDAY function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/weekday-function"
  - title: "Dynamic calendar formula - Excel formula | Exceljet"
    url: "https://exceljet.net/formulas/dynamic-calendar-formula"
  - title: "Excel WEEKDAY 函数 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-weekday-function/"
---

# SEQUENCE and WEEKDAY for dynamic calendar grids

SEQUENCE spills consecutive date serials into a rectangular grid. B1 holds a date in the target month, B3:H3 the Monday–Sunday headings and J2:J50 a list of dates to mark, without times.

1. Clear B4:H9. In B4 enter `=LET(first,EOMONTH($B$1,-1)+1,SEQUENCE(6,7,first-WEEKDAY(first,2)+1))`. Return type 2 counts Monday as 1.

2. Select B4:H9 and press Cmd+1 (Windows Ctrl+1). Set `Number > Custom > Type` to `d` to show only day numbers.
3. With B4 active choose `Home > Conditional Formatting > New Rule`. On Mac set **Style** to **Classic**. Choose **Use a formula to determine which cells to format**.

![February 2026 with events on the 3rd and 12th](./assets/monthly-calendar-grid.svg)

4. Use `=EOMONTH(B4,0)<>EOMONTH($B$1,0)` for a gray font. Add a fill rule `=COUNTIF($J$2:$J$50,B4)>0` over the same grid.

5. Try February 2026. The grid starts Monday 26 January. Only the event list and target month stay fixed as the rule moves across dates.
