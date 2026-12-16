---
name: wps-office-sheets-filter-arrays
title: "FILTER arrays and blocked spill ranges"
description: "Build row masks and release the output area for a resizable result."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "FILTER", "Source", "Blocked", "Spill"]
sources:
  - title: "How to use the FILTER Function"
    url: "https://www.wps.com/academy/how-to-use-the-filter-function/1863250/"
  - title: "什么是数组公式？什么是动态数组公式？"
    url: "https://help.wps.cn/c/et-gsyhs/2117185590493888514"
  - title: "表格文件使用公式提示SPILL，怎么解决？"
    url: "https://help.wps.cn/c/et-gsyhs/2117185588883275778"
---

# FILTER arrays and blocked spill ranges

On a dynamic-array build of Spreadsheets click a blank destination, type `=FILTER` in the formula bar and accept the function suggestion with Tab.

1. Enter `=FILTER(A2:C50,C2:C50>0,"—")` and press Return (Windows Enter). Each condition row corresponds to one source row.

2. Multiply tests for AND, as in `(B2:B50=E2)*(C2:C50>0)`. A sum greater than zero implements OR.

![Source · Blocked · Spill](./assets/sheets-filter-arrays.svg)

3. Edit the top-left formula cell. The result can grow downward and across three columns. The last argument is the empty-result fallback.

4. For `#SPILL!` remove obstructing values or merged cells from the output area, or move the formula. An unsupported function needs a compatible build or `Data > Filter`.
