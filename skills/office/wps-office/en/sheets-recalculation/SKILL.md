---
name: wps-office-sheets-recalculation
title: "Calculation modes and selective recalculation"
description: "Refresh one sheet or all formulas and exclude large what-if tables."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Manual", "Current sheet", "All formulas"]
sources:
  - title: "WPS Sheets Calculation Options Feature Guide for Mac"
    url: "https://help.wps.com/c/wps-sheets-formulas-functions/2119731668187656193-wps-sheets-calculation-options-feature-guide-for-mac"
  - title: "WPS Sheets Calculation Options Feature Guide"
    url: "https://help.wps.com/c/wps-sheets-formulas-functions/2104459972036907009-wps-sheets-calculation-options-feature-guide"
---

# Calculation modes and selective recalculation

Open `Formulas > Calculation Options` in Spreadsheets. **Automatic** updates dependent results when an input changes.

1. Choose **Manual** while changing many linked inputs. Displayed formula results can remain stale until the next calculation.

2. Press `Shift+Fn+F9` (`Shift+F9`) for the current worksheet. Use `Fn+F9` (`F9`) for all formulas when dependencies cross sheets.

![Manual · Current sheet · All formulas](./assets/sheets-recalculation.svg)

3. Choose **Automatic Except for Data Tables** to defer what-if grids while ordinary formulas continue updating.

4. Recalculation uses values already in the workbook. For a linked import refresh the connection first, then recalculate dependent formulas.
