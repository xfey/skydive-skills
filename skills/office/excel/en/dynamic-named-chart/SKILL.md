---
name: excel-dynamic-named-chart
title: "Dynamic chart series with INDEX-based named ranges"
description: "Use a shared row count to extend named ranges for series values and categories together."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Defined names, INDEX, dynamic chart, COUNTA]
sources:
  - title: "Names in formulas | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/names-in-formulas"
  - title: "INDEX function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/index-function"
  - title: "Select data for a chart | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/select-data-for-a-chart"
  - title: "Excel 定义动态名称教程 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-dynamic-name/"
  - title: "Keyboard shortcuts in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/excel/keyboard-shortcuts-in-excel"
---

# Dynamic chart series with INDEX-based named ranges

A named range can use INDEX as its final cell. In the example workbook **Trend.xlsx**, sheet **Log** uses column A for continuous category labels and B for values. Keep row 1 for headers and A2:A1000 free of totals.

1. Under `Formulas > Define Name` create workbook name **MonthsAxis**. Set **Refers to** to `=Log!$A$2:INDEX(Log!$A$2:$A$1000,COUNTA(Log!$A$2:$A$1000))`. On Mac, **Cmd+F3** opens **Define Name** directly.

2. Define **SeriesValues** as `=Log!$B$2:INDEX(Log!$B$2:$B$1000,COUNTA(Log!$A$2:$A$1000))`. Both endpoints count A so a missing value leaves the axis aligned.
3. Select the data and choose `Insert > Line or Area Chart > Line`, then open `Chart Design > Select Data`. Edit the value series and replace its values with `=Trend.xlsx!SeriesValues`.

![A new category extends both named ranges](./assets/dynamic-named-chart.svg)

4. Under **Horizontal (Category) Axis Labels** edit the range to `=Trend.xlsx!MonthsAxis`. On Mac use the category labels field of **Select Data Source**.

5. Add one category and value below the last row. COUNTA counts formulas returning empty text, so leave unused label cells truly empty. Increase the 1000 limit in both names together if needed.
