---
name: wps-office-sheets-sort
title: "Multilevel sort and selection expansion"
description: "Order records by key priority, values or colors while keeping rows intact."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Custom Sort", "Source", "Primary", "Secondary"]
sources:
  - title: "WPS Sheets Sort Function User Guide"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2104459954924146689-wps-sheets-sort-function-user-guide"
  - title: "WPS Sheets Sorting Feature Guide for Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2117807892692774914-wps-sheets-sorting-feature-guide-for-mac"
---

# Multilevel sort and selection expansion

Click inside the data and choose `Data > Sort > Custom Sort` in Spreadsheets. Include all columns belonging to each record.

1. If WPS asks, choose **Expand the selection** to move related cells together. Sorting only the key column changes its association with neighbors.

2. Identify the header row. Set the primary key, the sort basis and ascending or descending order. Numeric text can sort lexically, putting 10 before 2.

![Source · Primary · Secondary](./assets/sheets-sort.svg)

3. Add a second key for ties within each primary group. Put the more important key above the tie-breaker.

4. For a color sort select cell color or font color and pick the priority color. Add another level for the next color if needed.
