---
name: excel-custom-number-units
title: "Custom number formats for scaling, conditional colors and Chinese units"
description: "Compare display scaling with numeric conversion for 万 and 亿, and use color and condition codes."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Custom number format, millions, 万, 亿, color codes]
sources:
  - title: "Review guidelines for customizing a number format | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/review-guidelines-for-customizing-a-number-format"
  - title: "Excel custom number formats | Exceljet"
    url: "https://exceljet.net/articles/custom-number-formats"
  - title: "Excel 数字格式 6 个应用实例 - 懒人Excel"
    url: "https://www.lanrenexcel.com/6-excel-number-format-examples/"
---

# Custom number formats for scaling, conditional colors and Chinese units

A custom format changes the display while preserving the stored number. Helper formulas change the numeric unit. The examples use A2, a decimal point and a comma as the thousands separator.

1. Press Cmd+1 (Windows Ctrl+1). Under `Number > Custom` enter `#,##0.0,,"M"` in **Type**. Two trailing commas scale by one million.

2. For negative values in red and zero as a dash use `#,##0.0,,"M";[Red](#,##0.0,,"M");"-"`. The three sections handle positive, negative and zero.
3. For ten-thousands use `=A2/10000` in B2 with `#,##0.0"万"`. In C2 use `=A2/100000000` with `0.00"亿"` for hundred-millions.

![One amount shown in three scales](./assets/custom-number-units.svg)

4. For threshold colors on unscaled amounts try `[Red][<0]-#,##0;[Blue][>=1000000]#,##0;#,##0` on a separate copy. Put colors before conditions.

5. Sum the original column to avoid mixing units. Inspect the formula bar to distinguish a display change from a divided value.
