---
name: wps-office-sheets-consolidate
title: "Consolidate by position or label"
description: "Aggregate multiple source ranges into a single summary grid."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Position", "Label", "Function"]
sources:
  - title: "WPS Sheets Consolidate Feature User Guide"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2104459948955652097-wps-sheets-consolidate-feature-user-guide"
  - title: "WPS Sheets Merge Sheets Feature User Guide"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2104459948678828034-wps-sheets-merge-sheets-feature-user-guide"
---

# Consolidate by position or label

Click a blank destination cell and choose `Data > Consolidate` in Spreadsheets. WPS **Merge Sheets** is the separate command for appending intact records.

1. Choose Sum, Count, Average or another function. Select a source range in the reference box and click **Add** for each source.

2. Leave label options off for equal layouts. The first data cell in each range contributes to the same result by position.

![Position · Label · Function](./assets/sheets-consolidate.svg)

3. When rows differ in order, include their labels and enable the left column. Use the top row for column labels. Spelling variations create separate results.

4. WPS creates a static summary. Rerun Consolidate after source edits. Clearing the destination values will not remove records from the source sheets.
