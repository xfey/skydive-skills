---
name: excel-monthly-criteria-report
title: "SUMIFS and COUNTIFS with mixed references and date boundaries"
description: "Lock row and column headers independently and use an exclusive upper bound for timestamps."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [SUMIFS, COUNTIFS, EDATE, mixed references]
sources:
  - title: "SUMIFS function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/sumifs-function"
  - title: "COUNTIFS function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/countifs-function"
  - title: "Excel 根据日期按月汇总公式 - 懒人Excel"
    url: "https://www.lanrenexcel.com/month-sum/"
  - title: "Keyboard shortcuts in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/excel/keyboard-shortcuts-in-excel"
---

# SUMIFS and COUNTIFS with mixed references and date boundaries

SUMIFS sums the first range, while COUNTIFS takes only range–criterion pairs. On **Log**, A:D contain timestamp, group, status and amount. Each record occupies one row.

1. On a report sheet put groups in A2:A8. Enter `=DATE(2026,1,1)` in B1 and `=EDATE(B1,1)` in C1. Fill C1 to the right.

2. Format the headings as `mmm yyyy` via Cmd+1 (Windows Ctrl+1), **Number > Custom**. Keep the underlying dates.
3. In B2 enter `=SUMIFS(Log!$D$2:$D$5000,Log!$B$2:$B$5000,$A2,Log!$C$2:$C$5000,"Active",Log!$A$2:$A$5000,">="&B$1,Log!$A$2:$A$5000,"<"&EDATE(B$1,1))`.

![Start inclusive, next month exclusive](./assets/monthly.svg)

4. Fill across and down. `$A2` fixes the group column and `B$1` fixes the date row. The strict upper bound includes every time on January 31. To switch between `$A2` and `A$2`, select the reference in the formula bar and press **Cmd+T** (Windows **F4**) until the desired form appears.

5. For counts, use the same headers on a second sheet and enter `=COUNTIFS(Log!$B$2:$B$5000,$A2,Log!$C$2:$C$5000,"Active",Log!$A$2:$A$5000,">="&B$1,Log!$A$2:$A$5000,"<"&EDATE(B$1,1))`. Keep all ranges the same size.

![A strict upper bound includes late timestamps](./assets/monthly-criteria-report.svg)
