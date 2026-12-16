---
name: excel-pivot-parent-running-total
title: "PivotTable Show Values As for parent shares and running totals"
description: "Repeat a value field to compare raw totals, each item's share of its parent and a running total by base field."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [PivotTable, Show Values As, parent row, running total]
sources:
  - title: "Show different calculations in PivotTable value fields | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/show-different-calculations-in-pivottable-value-fields"
  - title: "Excel 数据透视表教程：数据透视表 4 个区域及其变化规律 - 懒人Excel"
    url: "https://www.lanrenexcel.com/pivot-table-tutorial-4-area/"
---

# PivotTable Show Values As for parent shares and running totals

**Show Values As** transforms an aggregate while retaining the original source data. Use nested row fields Group and Item, a Month field with one year of month-start dates and a numeric Amount.

1. Choose `Insert > PivotTable`. Put Group above Item in **Rows** and Month in **Columns**. Ungroup automatic date levels and sort oldest first.

2. Drag Amount into **Values** three times as **Sum**. Keep **∑ Values** below Month in **Columns**.
3. Right-click a number in the second copy. Choose `Show Values As > % of Parent Row Total`. On Mac open **More Options** if needed.

![Parent subtotal as denominator and month as base field](./assets/pivot-parent-running-total.svg)

4. For the third copy choose `Show Values As > Running Total In`. Set **Base field** to Month. The total follows the visible month order for each item.

5. In **Value Field Settings** rename the copies **Share** and **Running total**. The share divides by the current month's parent subtotal. The running total adds successive months for the same item.
