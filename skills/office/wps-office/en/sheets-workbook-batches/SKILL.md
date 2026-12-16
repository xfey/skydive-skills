---
name: wps-office-sheets-workbook-batches
title: "Split workbooks by tab count or interval"
description: "Choose which dimension to fix when partitioning a multi-sheet workbook."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Fixed Pages", "Page Range", "File count"]
sources:
  - title: "Guide to Sheets Split and Merge"
    url: "https://help.wps.com/c/wps-member-services-features/2100068840685760514-guide-to-sheets-split-and-merge"
  - title: "Guide to Using the Split Sheet Feature in WPS Sheets on Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2117537085630492674-guide-to-using-the-split-sheet-feature-in-wps-sheets-on-mac"
  - title: "WPS Sheets Split Feature User Guide"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2104459954395664386-wps-sheets-split-feature-user-guide"
---

# Split workbooks by tab count or interval

In Spreadsheets right-click a sheet tab and choose `Split Sheets > Split Workbook`. On ribbons with singular labels use `Home > Worksheet > Split Sheet`. This is a WPS member tool.

1. The unit in this dialog is a worksheet in tab order. A worksheet with several printed pages still counts as one tab.

2. Choose **Fixed Pages** to specify tabs per output. Eight sheets split in groups of three produce files containing 3, 3 and 2 tabs.

![Fixed Pages · Page Range · File count](./assets/sheets-workbook-batches.svg)

3. Use **Page Range** to take a consecutive interval. Positions 3 through 5 include three worksheets. Move tabs beforehand if they must stay together.

4. **Evenly Divide by Document Count** fixes the number of files. With eight tabs and two outputs each receives four. Inspect cross-sheet references in the resulting files.
