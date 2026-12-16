---
name: wps-office-sheets-subtotals
title: "Subtotals and outline levels"
description: "Group contiguous records, add nested summaries and collapse detail."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Outline", "Detail", "Subtotal", "Grand total"]
sources:
  - title: "WPS Spreadsheet Subtotal Usage Guide"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2104459917926191105-wps-spreadsheet-subtotal-usage-guide"
  - title: "WPS Sheets Group/Ungroup Usage Guide"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2104459918433701890-wps-sheets-group-ungroup-usage-guide"
---

# Subtotals and outline levels

Sort by the grouping column first, then select a cell in the list and open `Data > Subtotal` in Spreadsheets.

1. Choose the grouping field, a function such as Sum or Average, and each numeric column to summarize. A new group begins at each change in the field.

2. Place results below detail for trailing totals. Use the outline level buttons to switch between grand total, group totals and detail.

![Detail · Subtotal · Grand total](./assets/sheets-subtotals.svg)

3. For nested groups sort by both keys first. Generate the outer level, then clear **Replace current subtotals** when adding the inner one.

4. **Remove All** in Subtotal clears generated totals and their outline. For manually defined detail blocks use `Data > Group`.
