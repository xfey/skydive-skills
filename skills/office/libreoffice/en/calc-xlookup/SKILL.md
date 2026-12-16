---
name: libreoffice-calc-xlookup
title: "XLOOKUP match and search modes"
description: "Select parallel arrays, handle missing keys and search from the last row."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "XLOOKUP", "Match Mode", "Search Mode"]
sources:
  - title: "XLOOKUP Function"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/func_xlookup.html"
  - title: "Function Wizard"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/04060000.html"
---

# XLOOKUP match and search modes

Choose `Insert > Function` and search for `XLOOKUP`. The lookup array and return array can be in either column order.

1. `=XLOOKUP(E2;A2:A99;C2:C99;"")` looks for E2 in A and returns the same row from C. Align both arrays to the same records.

2. The fourth argument supplies a fallback for a missing key. Omit it to expose `#N/A`.

![Key · Lookup · Return](./assets/calc-xlookup.svg)

3. Match mode `0` is exact. Use `-1` for exact or next smaller and `1` for exact or next larger.

4. Append `;0;-1` after the fallback to return the last exact match. Binary modes `2` and `-2` require ascending and descending data respectively.
