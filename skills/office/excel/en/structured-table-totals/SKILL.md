---
name: excel-structured-table-totals
title: "Excel table calculated columns and filter-aware totals with SUBTOTAL"
description: "Use current-row references, automatic formula fill and SUBTOTAL function numbers 9 and 109."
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

# Excel table calculated columns and filter-aware totals with SUBTOTAL

Structured references follow table growth. A1:D1 contains **Group, Factor, Weight, Result**. Leave the result column empty for the calculated field.

1. Select the range including column D. Press **Cmd+T** (Windows **Ctrl+T**) or choose `Insert > Table`. Check **My table has headers**. On the **Table Design** tab (also called **Table** on Mac), set **Table Name** to `DataSet`.
2. In the first Result cell enter `=ROUND([@Factor]*[@Weight],2)`. The `@` selects the current row. Excel fills the column and extends the formula when you press **Tab** in the bottom-right data cell.

![Current-row references fill each new row](./assets/column.svg)

3. On the same table tab enable **Total Row**. Open the Result total dropdown and select **Sum**. Excel writes `=SUBTOTAL(109,[Result])`. Code **109** excludes filtered rows and manually hidden rows.
4. Outside the table enter `=SUM(DataSet[Result])` in **G2**. The column reference excludes both header and Total Row. In **G3** enter `=IFERROR(SUBTOTAL(109,DataSet[Result])/G2,0)` and apply **Percentage**.
5. Filter Group to A. With 60 and 90 visible and 50 filtered out, G3 is 75%. Use function number `9` to include manually hidden rows or `109` to exclude them. Both ignore filtered-out rows.

![Filtering changes SUBTOTAL while SUM retains all rows](./assets/filter.svg)
