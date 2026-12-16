---
name: word-three-line-tables
title: "Three-line tables and selective borders"
description: "Apply heavier outer rules and a lighter header rule while retaining nonprinting cell guides."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Borders and Shading", "Line Weight", "Three-line table", "Gridlines"]
sources:
  - title: "Set or change table properties | Microsoft Support"
    url: "https://support.microsoft.com/en-us/office/security-privacy/set-or-change-table-properties"
  - title: "Using Tables for Organizing and Formatting in Microsoft Word"
    url: "https://www.addbalance.com/usersguide/tables.htm"
---

# Three-line tables and selective borders

A **three-line table** needs top and bottom borders on the table and one bottom border on the header block. Vertical and internal body rules stay off.

1. Select the whole table with its move handle. Use `Table Design > Borders > No Border` and remove unwanted **Shading** or **Banded Rows** from the current style.

2. Choose a solid **Line Style** and set **Line Weight** to 1.5 pt, for example. Apply **Top Border** and **Bottom Border** to the whole selection.

![Border scope and sample line weights](./assets/three-line-tables.svg)

3. Select the last header row only, change weight to 0.75 pt and apply **Bottom Border**. In **Borders and Shading** use **Apply to > Cell** for a rule under selected cells only.

4. Toggle `Table Layout > View Gridlines` to see cell boundaries while editing. Gridlines do not print. In a multipage table select the top rows and use **Repeat Header Rows**.
