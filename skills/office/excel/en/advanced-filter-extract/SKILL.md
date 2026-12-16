---
name: excel-advanced-filter-extract
title: "Advanced Filter criteria ranges and unique record extraction"
description: "Repeat a field header for range tests, combine criteria by row and copy distinct results."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Advanced Filter, unique records, AND, OR, criteria range]
sources:
  - title: "Filter by using advanced criteria | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/filter-by-using-advanced-criteria"
  - title: "Filter for unique values or remove duplicate values | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/get-started/filter-for-unique-values-or-remove-duplicate-values"
  - title: "Advanced Filter in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/examples/advanced-filter.html"
---

# Advanced Filter criteria ranges and unique record extraction

**Advanced Filter** interprets conditions on the same row as AND and different rows as OR. Use ID, Group and Amount in A1:C500 with headers in row 1. Keep the criteria block separate from the list.

1. Copy headers into E1:G1 in this order **Group**, **Amount**, **Amount**. Repeating the last header lets one row test two bounds.

2. Fill E2:G2 with A, `>=100`, `<500`. Enter B and `>=800` in E3:F3. Leave G3 empty.
3. Choose `Data > Advanced > Copy to another location`. Use `$A$1:$C$500` for **List range**, `$E$1:$G$3` for **Criteria range** and `$I$1` for **Copy to**.

![E1:G3 contains two alternative tests](./assets/advanced-filter-extract.svg)

4. Choose **OK**. Group A requires 100 ≤ Amount < 500. Group B requires Amount ≥ 800. Do not include an entirely blank criteria row as it matches every record.

5. To extract distinct IDs rerun **Advanced** on the populated ID column in I including its header. Clear **Criteria range**, copy to M1 and check **Unique records only**.
