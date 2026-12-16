---
name: wps-office-sheets-compare
title: "Smart Toolbox range comparison"
description: "Mark or extract values shared by two ranges and values unique to one side."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Data Comparison", "Source", "Overlap", "Comparison"]
sources:
  - title: "WPS Sheets Data Comparison Feature User Guide"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2104459955716870146-wps-sheets-data-comparison-feature-user-guide"
  - title: "Guide to Using the Data Comparison Feature in WPS Sheets for Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2120355278434942978-guide-to-using-the-data-comparison-feature-in-wps-sheets-for-mac"
---

# Smart Toolbox range comparison

Choose `Member Exclusive > Smart Toolbox > Data Comparison` in Spreadsheets. The member commands compare a source range with a second range.

1. Select the source keys and the comparison keys without their headings. Standardize spaces and text versus numeric IDs before matching.

2. **Mark Duplicate Data** highlights matches in place. **Extract Duplicate Data** produces a separate result for the matched set.

![Source · Overlap · Comparison](./assets/sheets-compare.svg)

3. Choose **Mark Unique Data** or **Extract Unique Data** for missing counterparts. Check the source side before interpreting a difference.

4. For source A,B and comparison B,C the shared key is B. A occurs only on the source side, C only on the comparison side.
