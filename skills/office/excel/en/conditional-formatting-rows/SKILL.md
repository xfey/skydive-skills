---
name: excel-conditional-formatting-rows
title: "Highlight overdue invoices and duplicate IDs"
description: "Use mixed references to color whole rows by deadline and mark duplicate invoice numbers independently."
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
---

# Highlight overdue invoices and duplicate IDs

Use columns **A:D** for invoice ID, customer, due date and status. The first data row is **2**. Store due dates as Excel dates and use **Paid** for settled invoices.

1. Drag from **A2** to **D200** so A2 is active. Choose `Home > Conditional Formatting > New Rule`. On Mac set **Style** to **Classic**. Choose **Use a formula to determine which cells to format**.
2. Enter `=AND(ISNUMBER($C2),$C2<TODAY(),$D2<>"Paid")`. Choose a red fill via **Format** (Mac **Format with > Custom Format**). The dollar signs lock C and D across the row. The row number advances from 2 to 200.

![The rule in each column checks the date and status on its own row](./assets/anchors.svg)

3. For the same range add an amber fill with `=AND(ISNUMBER($C2),$C2>=TODAY(),$C2<TODAY()+7,$D2<>"Paid")`. It covers today through day six. Both rules skip empty dates.
4. Select **A2:A200** only. Add `=AND($A2<>"",COUNTIF($A$2:$A$200,$A2)>1)` with **bold type** to mark every occurrence of a repeated ID, including the first.
5. Open `Home > Conditional Formatting > Manage Rules`. Check **Applies to** for the fills (`=$A$2:$D$200`) and the font (`=$A$2:$A$200`). Leave **Stop If True** off so a duplicate can also be overdue.

![An overdue duplicate keeps its red row fill and bold ID](./assets/invoices.svg)
