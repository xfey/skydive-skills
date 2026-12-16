---
name: wps-office-sheets-advanced-filter
title: "Advanced Filter criteria and extraction"
description: "Encode AND and OR conditions in a worksheet criteria block."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Advanced Filter", "Same row", "Two rows", "Extract"]
sources:
  - title: "WPS Sheets Filter Feature Usage Guide"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2104459961093967873-wps-sheets-filter-feature-usage-guide"
  - title: "WPS Sheets Filter Feature Guide for Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2117808629229334529-wps-sheets-filter-feature-guide-for-mac"
  - title: "How to Use Advanced Filter in Excel With Multiple Criteria"
    url: "https://www.wps.com/academy/how-to-use-advanced-filter-in-excel-with-multiple-criteria-quick-tutorials-1864498/"
  - title: "User Guide for Advanced Filter Mode"
    url: "https://help.wps.com/c/wps-member-services-features/2100068838794129409-user-guide-for-advanced-filter-mode"
---

# Advanced Filter criteria and extraction

Open `Data > Filter > Advanced Filter` in Spreadsheets. Some editions reserve advanced mode for members. For simple selection use **Filter**.

1. Create a separate criteria block with matching column headings. Include the header row in both the list range and criteria range.

2. Conditions on one row are AND tests. Repeat the heading **Score** over two columns with `>=60` and `<90` on that row to specify a bounded interval.

![Same row · Two rows · Extract](./assets/sheets-advanced-filter.svg)

3. A second criteria row is an OR alternative. Keep fully blank rows outside the criteria range to avoid matching everything.

4. Filter in place to hide nonmatches, or select a copy destination for extracted records. Enable unique records to collapse duplicates. Reapply after editing criteria.
