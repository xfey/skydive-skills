---
name: libreoffice-calc-database-ranges
title: "Database ranges and saved operations"
description: "Define a record block with headers and reapply its sort and filter settings."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Database Ranges", "Define Range", "Refresh Range"]
sources:
  - title: "Defining Database Ranges"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/database_define.html"
  - title: "Define Database Range"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/12010000.html"
  - title: "Refresh Range"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/12100000.html"
---

# Database ranges and saved operations

Select a rectangular block with column labels and choose `Data > Define Range`.

1. Enter a name and check the sheet and boundary addresses. Mark column headers so the first row supplies field names.

2. Add the definition. Use `Data > Select Range` to select it again before applying sorting, filtering or subtotals.

![Header · Database range · Refresh](./assets/calc-database-ranges.svg)

3. Use `Data > Refresh Range` to refresh an import and reapply stored operations. Edit the range if appended rows lie outside it.

4. For a reusable formula alias or expression use `Sheet > Named Ranges and Expressions`. Database ranges also retain record operations.
