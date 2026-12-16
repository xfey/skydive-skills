---
name: excel-what-if-data-tables
title: "One- and two-variable Data Tables for sensitivity analysis"
description: "Map row and column test values to model inputs and recalculate a complete sensitivity matrix."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [What-If Analysis, Data Table, sensitivity, two variables]
sources:
  - title: "Calculate multiple results by using a data table | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/calculate-multiple-results-by-using-a-data-table"
  - title: "Calculate multiple results by using a data table in Excel for Mac | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/calculate-multiple-results-by-using-a-data-table-in-excel-for-mac"
  - title: "Data Tables in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/examples/data-tables.html"
---

# One- and two-variable Data Tables for sensitivity analysis

A Data Table temporarily substitutes header values into model inputs on the same sheet. In this example enter 30, 100 and 18 in B2:B4. B5 contains `=(B2-B4)*B3-500`.

1. For one variable leave D2 empty. Enter 80, 100, 120 down D3:D5 and `=B5` in E2. Select D2:E5.

2. Open `Data > What-If Analysis > Data Table`. Leave **Row input cell** empty. Set **Column input cell** to B3 and confirm. E4 should show 700.
3. For two variables put `=B5` in G2, test values 28, 30, 32 in H2:J2 and 80, 100, 120 in G3:G5. The corner cell must reference the output formula.

![Where the trial values enter the model](./assets/table.svg)

4. Select G2:J5 and reopen **Data Table**. Set **Row input cell** to B2 for the top row and **Column input cell** to B3 for the left column.

5. Change the headers to test new inputs. To rebuild, clear the entire result block H3:J5 together. Excel treats it as one array.

![Top row values feed B2 and first column values feed B3](./assets/what-if-data-tables.svg)
