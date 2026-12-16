---
name: word-table-formulas
title: "Table formulas, positional arguments and field updates"
description: "Calculate with directional ranges or cell addresses and refresh formula fields after changing inputs."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Formula", "SUM ABOVE", "A1 references", "Number format"]
sources:
  - title: "Use a formula in a Word table | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/use-a-formula-in-a-word-table"
  - title: "Using Tables for Organizing and Formatting in Microsoft Word"
    url: "https://www.addbalance.com/usersguide/tables.htm"
---

# Table formulas, positional arguments and field updates

A Word table formula is a field. Word evaluates it on insertion and on update, so edited values can leave an old result visible.

1. Click an empty result cell. Choose `Table Layout > Formula` (Mac also `Table > Formula`). Replace the proposed formula if the inferred direction is wrong.

2. Use `=SUM(ABOVE)` for the column above or `=SUM(LEFT)` for the row to the left. Use zeros in blank numeric cells to avoid an unintended stop in a positional range.

![Formula fields with B2 = 4 and B3 = 6](./assets/table-formulas.svg)

3. For fixed bounds use `=SUM(B2:B4)` or `=PRODUCT(B2,C2)`. Columns start at A, rows at 1 including the header. Choose **Number format** such as `#,##0.00`.

4. Select a result and press `Shift+F9` to inspect the field. Select the whole table and press `F9` to recalculate. Recheck explicit cell addresses after inserting or deleting rows.
