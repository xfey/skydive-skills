---
name: excel-structured-table-totals
title: "Build an expanding order table with filter-aware totals"
description: "Turn line amounts into a calculated column and compare visible sales with the full table total."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Excel table, structured references, calculated column, Total Row, SUBTOTAL]
sources:
  - title: "Using structured references with Excel tables | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/using-structured-references-with-excel-tables"
  - title: "Total the data in an Excel table | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/get-started/total-the-data-in-an-excel-table"
  - title: "Keyboard shortcuts in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/excel/keyboard-shortcuts-in-excel"
  - title: "Excel Tables | Exceljet"
    url: "https://exceljet.net/articles/excel-tables"
---

# Build an expanding order table with filter-aware totals

Start with **Region, Qty, Price, Amount** in A1:D1. Enter orders in A:C and leave the Amount cells blank.

1. Select the range including column D. Press **Cmd+T** (Windows **Ctrl+T**) or choose `Insert > Table`. Check **My table has headers**. On the **Table Design** tab (also called **Table** on Mac), set **Table Name** to `Orders`.
2. In the first Amount cell enter `=ROUND([@Qty]*[@Price],2)`. Excel fills the calculated column. The `@` selects the current row. Press **Tab** in the last cell of the last row to append an order with the formula already in place.

![Each order uses its own quantity and price as the table expands](./assets/column.svg)

3. On the same table tab enable **Total Row**. Open the Amount total dropdown and select **Sum**. Excel writes `=SUBTOTAL(109,[Amount])`. Code **109** excludes filtered rows and manually hidden rows.
4. Outside the table enter `=SUM(Orders[Amount])` in **G2**. The column reference excludes both header and Total Row. In **G3** enter `=IFERROR(SUBTOTAL(109,Orders[Amount])/G2,0)` and apply **Percentage**.
5. Filter **Region** to **East**. With 60 and 90 visible and 50 hidden, the Total Row reads **150**, G2 stays **200** and G3 shows **75%**.

![A Region filter changes the subtotal and visible share while all sales stay at 200](./assets/filter.svg)
