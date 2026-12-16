---
name: excel-weighted-unit-cost
title: "Conditional weighted averages with SUMPRODUCT and SUMIF"
description: "Apply the same criterion to the weighted sum and total weight and handle zero denominators."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [SUMPRODUCT, weighted average, weighted sum, criteria]
sources:
  - title: "SUMPRODUCT function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/sumproduct-function"
  - title: "Weighted average - Excel formula | Exceljet"
    url: "https://exceljet.net/formulas/weighted-average"
  - title: "Excel SUMPRODUCT 函数 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-sumproduct-function/"
  - title: "Keyboard shortcuts in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/excel/keyboard-shortcuts-in-excel"
---

# Conditional weighted averages with SUMPRODUCT and SUMIF

The conditional weighted mean is the sum of weight × value divided by the sum of weights for the same rows. Use A:C for group, weight and value. Both numeric fields must cover the same records.

1. Place group criteria in E2:E10. Fix the source ranges with absolute references and leave E2 relative for fill-down. To cycle references in the formula bar use **Cmd+T** (Windows **F4**).

2. In F2 calculate the denominator with `=SUMIF($A$2:$A$500,E2,$B$2:$B$500)`.
3. In G2 use `=SUMPRODUCT(--($A$2:$A$500=E2),$B$2:$B$500,$C$2:$C$500)`. The double minus turns matches into 1 and other rows into 0.

![Weighted sum divided by total weight](./assets/weighted-unit-cost.svg)

4. Enter `=IF(F2=0,"",G2/F2)` in H2 and fill F:H down. Keep the three SUMPRODUCT arrays the same height.

5. Press Cmd+1 (Windows Ctrl+1) and choose **Number** with two decimal places. For values 8 and 12 weighted 10 and 90, the result is 11.60. A simple mean would give 10.
