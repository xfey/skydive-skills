---
name: wps-office-sheets-duplicates
title: "Duplicate highlighting, rejection and removal"
description: "Inspect repeated values and define which columns make a row unique."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Highlight", "ID", "ID + date"]
sources:
  - title: "WPS Sheets Duplicates Feature User Guide"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2104459964575240194-wps-sheets-duplicates-feature-user-guide"
  - title: "WPS表格重复项功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2104459964575240194"
---

# Duplicate highlighting, rejection and removal

In Spreadsheets select a key column and open `Data > Duplicates > Set Highlight Duplicates`. Repeated cells receive a colored background.

1. Use **Count Duplicate Occurrences** for frequencies. **Clear Highlight Duplicates** removes the visual marking while preserving rows.

2. Enable **Reject Duplicate Entry** for future edits. The restriction has its own clear command and leaves existing repeats for separate cleanup.

![Highlight · ID · ID + date](./assets/sheets-duplicates.svg)

3. For removal select the whole table and choose `Data > Remove Duplicates`. Exclude the header and tick only the identifying columns.

4. A single ID collapses all rows with that ID. ID plus date keeps different dates. Sort preferred rows first before keeping one occurrence.
