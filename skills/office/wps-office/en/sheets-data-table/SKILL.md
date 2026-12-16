---
name: wps-office-sheets-data-table
title: "One- and two-input data tables"
description: "Map trial values across a grid to model inputs and read their intersections."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Data Table", "Row input", "Column input", "Intersection"]
sources:
  - title: "WPS Sheets Data Table Usage Guide"
    url: "https://help.wps.com/c/wps-sheets-import-analysis/2104459974515740674-wps-sheets-data-table-usage-guide"
  - title: "WPS Sheets Calculation Options Feature Guide"
    url: "https://help.wps.com/c/wps-sheets-formulas-functions/2104459972036907009-wps-sheets-calculation-options-feature-guide"
---

# One- and two-input data tables

In Spreadsheets prepare a grid for `Data > What-If Analysis > Data Table`. Suppose C1 contains `=A1*B1` and both input cells hold numbers.

1. For two inputs put `=C1` in E3. Enter 2 and 4 across F3:G3 and 5 and 6 down E4:E5. Select E3:G5 including blank result cells.

2. Open the command. Set **Row input cell** to A1 for the values across the top. Set **Column input cell** to B1 for values down the left.

![Row input · Column input · Intersection](./assets/sheets-data-table.svg)

3. F4 now evaluates 2 × 5 and G5 evaluates 4 × 6. Changing a trial value affects its row or column of results.

4. For only vertical trials put the result reference one row above and one column to the right of the trials, and leave the row input empty.
