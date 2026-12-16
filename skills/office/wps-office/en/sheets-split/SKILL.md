---
name: wps-office-sheets-split
title: "Split a worksheet by value or a workbook by tab"
description: "Choose whether distinct values or existing sheet boundaries determine the outputs."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Source", "By content", "By sheet", "Split Sheet", "Smart Toolbox"]
sources:
  - title: "Guide to Using the Split Sheet Feature in WPS Sheets on Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2117537085630492674-guide-to-using-the-split-sheet-feature-in-wps-sheets-on-mac"
  - title: "WPS Sheets Split Feature User Guide"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2104459954395664386-wps-sheets-split-feature-user-guide"
---

# Split a worksheet by value or a workbook by tab

In Spreadsheets on Mac or Windows open `Home > Worksheet > Split Sheet`. WPS also exposes the member tool in `Member Exclusive > Smart Toolbox`.

1. Choose **Split worksheet by content** for one table. Set the data range and the column whose distinct values determine the partitions.

2. Keep the header outside the key values. Normalize trailing spaces and decide how to handle blank keys before creating groups.

![Source · By content · By sheet](./assets/sheets-split.svg)

3. For keys A,B,A the A output contains both A rows even when they were separated in the source.

4. Use **Split workbook by worksheet** when tabs are already the units. Select the tabs and output location. Formulas that depend on other tabs may still reference the original file.
