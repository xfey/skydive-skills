---
name: libreoffice-calc-pivot-grouping
title: "Pivot grouping, percentages and refresh"
description: "Group dates and numbers, change the value basis and refresh source records."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Pivot Table", "Grouping", "Drill-down"]
sources:
  - title: "Grouping"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/12090400.html"
  - title: "Data field"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/12090105.html"
  - title: "Updating Pivot Tables"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/datapilot_updatetable.html"
---

# Pivot grouping, percentages and refresh

Select a date or number label inside the pivot table and choose `Data > Group and Outline > Group` (`F12`).

1. Choose calendar units such as years and months for true dates. Numeric bins use a start, end and interval.

2. Open the table’s **Properties** and double-click a data field. Expand **More** and choose a displayed value such as **% of row** to change the denominator.

![Group · Show as · Refresh](./assets/calc-pivot-grouping.svg)

3. Double-click a result cell to inspect underlying records on a new sheet when drill-down is enabled. That extract is independent.

4. After source edits use `Data > Pivot Table > Refresh`. Extend the defined source first if new records fall outside it.
