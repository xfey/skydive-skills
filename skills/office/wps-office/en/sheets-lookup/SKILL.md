---
name: wps-office-sheets-lookup
title: "Exact lookups with VLOOKUP and XLOOKUP"
description: "Select the search column and return array and handle absent or duplicate keys."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "VLOOKUP", "XLOOKUP", "search_mode"]
sources:
  - title: "How to use the VLOOKUP function"
    url: "https://www.wps.com/academy/how-to-use-the-vlookup-function/1864293/"
  - title: "The Advanced XLOOKUP Function"
    url: "https://www.wps.com/academy/the-advanced-xlookup-function/1863321/"
  - title: "VLOOKUP函数 查询指定条件的结果-WPS学堂"
    url: "https://www.wps.cn/learning/course/detail/id/46.html"
  - title: "XLOOKUP函数的 使用方法-WPS学堂"
    url: "https://www.wps.cn/learning/course/detail/id/330330.html"
---

# Exact lookups with VLOOKUP and XLOOKUP

Click **Insert Function** beside the formula bar in Spreadsheets. Open **Lookup and Reference** or search for `VLOOKUP`.

1. In `=VLOOKUP(E2,$A$2:$C$100,3,FALSE)` the first column A supplies keys. Index 3 counts from A and returns C. FALSE requests an exact match.

2. Lock the table before dragging the fill handle. Omitting the fourth argument enables approximate matching and requires ordered keys for predictable results.

![VLOOKUP · XLOOKUP · Reverse](./assets/sheets-lookup.svg)

3. Where XLOOKUP appears in the function list use `=XLOOKUP(E2,$C$2:$C$100,$A$2:$A$100,"—")` to search C and return from A. Keep both arrays equally tall.

4. The fourth XLOOKUP argument handles missing keys. A repeated key normally returns the first match. Add `,0,-1` after the fallback for a reverse exact search.
