---
name: excel-grouped-sheet-formulas
title: "Grouped worksheets for simultaneous formula and format edits"
description: "Select contiguous or separate tabs and apply the same relative formulas to matching ranges."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Group worksheets, Ungroup Sheets, formulas, monthly templates]
sources:
  - title: "Group worksheets | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/group-worksheets"
  - title: "Group Worksheets in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/examples/group-worksheets.html"
---

# Grouped worksheets for simultaneous formula and format edits

Grouping worksheet tabs applies edits to the same addresses on every selected sheet. The example uses three matching layouts with input columns B:C and a calculated range D2:D50.

1. Select the Jan tab and Shift-click Mar to include every intervening tab. For nonadjacent tabs use Cmd-click on Mac or Ctrl-click on Windows.

2. Check the selected tabs before editing. Any value or formula entered in the group replaces the same cell on each selected sheet.
3. Type **Amount** in D1 and `=B2*C2` in D2. Select D2:D50 and choose `Home > Fill > Down`. References stay local to each sheet.

![Identical relative formulas refer to each sheet's own inputs](./assets/grouped-sheet-formulas.svg)

4. Use Cmd+1 (Windows Ctrl+1) and set **Number** to two decimals. The format propagates without changing the underlying numeric values.

5. Right-click a selected tab and choose **Ungroup Sheets**. Switch between months to see the same D2 formula calculate different amounts.
