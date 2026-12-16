---
name: wps-office-sheets-pivot-layout
title: "PivotTable field areas and refresh"
description: "Place dimensions, change aggregation and extend a source range."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "PivotTable", "Rows", "Columns", "Values"]
sources:
  - title: "Guide to Using PivotTable Feature in Sheets Collaboration Mode for Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2122259106508816385-guide-to-using-pivottable-feature-in-sheets-collaboration-mode-for-mac"
  - title: "Guide to Using PivotTable Feature in Sheets Collaboration Mode"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2104459935802314753-guide-to-using-pivottable-feature-in-sheets-collaboration-mode"
  - title: "Learn pivot table from the beginning"
    url: "https://www.wps.com/academy/learn-pivot-table-from-the-beginning/1861480/"
  - title: "How to Refresh the Pivot Table in WPS Spreadsheet"
    url: "https://www.wps.com/academy/how-to-refresh-the-pivot-table-in-wps-spreadsheet-quick-tutorials-1861749/"
---

# PivotTable field areas and refresh

Select a cell in a contiguous range with unique headers and choose `Insert > PivotTable`. Confirm the range and a new sheet or an empty destination.

1. Click the pivot to show its field pane. In collaboration mode open **Field Configuration**. Drag categories to Rows, periods to Columns and amounts to Values.

2. Use Filters to restrict the whole pivot. Reorder two row fields to change which groups nest inside which.

![Rows · Columns · Values](./assets/sheets-pivot-layout.svg)

3. Open the value field settings for Sum, Count or Average. Unexpected Count often means the source contains text amounts. Fix those and refresh.

4. Refresh from the pivot’s context menu after edits. If new rows lie beyond the source range, extend **Data Source** first. **Display Configuration** controls totals in collaboration mode.
