---
name: excel-conditional-formatting-rows
title: "Formula-based conditional formatting with mixed references and rule priority"
description: "Anchor columns for row-wide fills, set Applies to ranges and control how overlapping rules combine."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [conditional formatting, mixed references, TODAY, COUNTIF, duplicates, deadlines]
sources:
  - title: "Use conditional formatting to highlight information in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/use-conditional-formatting-to-highlight-information-in-excel"
  - title: "Use a formula to apply conditional formatting in Excel for Mac | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/use-a-formula-to-apply-conditional-formatting-in-excel-for-mac"
  - title: "Highlight entire rows - Excel formula | Exceljet"
    url: "https://exceljet.net/formulas/highlight-entire-rows"
  - title: "Keyboard shortcuts in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/excel/keyboard-shortcuts-in-excel"
---

# Formula-based conditional formatting with mixed references and rule priority

A formula rule is evaluated relative to the active cell. For A2:D200, use column A as a key, C as a date and D as a status.

1. Select **A2:D200** from the top left so A2 is active. Choose `Home > Conditional Formatting > New Rule`. On Mac set **Style** to **Classic**. Choose **Use a formula to determine which cells to format**.
2. Enter `=AND(ISNUMBER($C2),$C2<TODAY(),$D2<>"Closed")`. Choose a red fill via **Format** (Mac **Format with > Custom Format**). The dollar signs lock C and D across the row. The row number advances from 2 to 200. Select the reference while editing and press **Cmd+T** (Windows **F4**) to cycle reference types.

![Each column checks the same date and status within a row](./assets/anchors.svg)

3. For the same range add an amber fill with `=AND(ISNUMBER($C2),$C2>=TODAY(),$C2<TODAY()+7,$D2<>"Closed")`. It covers today through day six. Both rules skip empty dates.
4. Select **A2:A200** only. Add `=AND($A2<>"",COUNTIF($A$2:$A$200,$A2)>1)` with **bold type** to mark every occurrence of a repeated ID, including the first.
5. In `Home > Conditional Formatting > Manage Rules`, check **Applies to** and use the arrows to set priority. If two rules specify different fills, Excel uses the higher one. Leave **Stop If True** clear so a lower rule can still add bold type.

![Row fills and bold duplicate keys can apply together](./assets/invoices.svg)
