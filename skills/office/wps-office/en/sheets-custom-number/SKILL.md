---
name: wps-office-sheets-custom-number
title: "Custom number formats and display precision"
description: "Control padding, optional decimal places, units and negative display without changing the value."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Custom number format", "Padding", "Decimal", "Negative"]
sources:
  - title: "WPS Sheets Number Format Feature User Guide for Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2117423003518550018-wps-sheets-number-format-feature-user-guide-for-mac"
  - title: "WPS Sheets Number Format Feature User Guide"
    url: "https://help.wps.com/c/wps-sheets-data-formats/2104459975040028674-wps-sheets-number-format-feature-user-guide"
  - title: "How to create custom number format with text in Excel"
    url: "https://www.wps.com/academy/how-to-create-custom-number-format-with-text-in-excel-quick-tutorials-1864688/"
---

# Custom number formats and display precision

Select cells and right-click `Format Cells > Number > Custom` in Spreadsheets. Enter a format code and inspect the sample before applying.

1. Use `0` for a required digit and `#` for an optional one. `00000` displays 37 as 00037, while calculations still use 37.

2. Use `0.0#` for one required and one optional decimal place. A displayed rounded result can differ from the value used in totals.

![Padding · Decimal · Negative](./assets/sheets-custom-number.svg)

3. A code such as `0.0" kg"` adds a visible suffix to numeric cells. To style negatives independently use `0.0;(0.0);"-";@` for positive, negative, zero and text sections.

4. Choose Text before entering long identifiers that must retain every digit. Padding cannot recover digits lost to earlier numeric conversion.
