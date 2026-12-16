---
name: excel-power-query-merge-audit
title: "Power Query left outer and left anti joins"
description: "Match single or composite keys, expand nested tables and distinguish unmatched rows from empty field values."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Power Query, Merge Queries, Left Outer, Left Anti, reconciliation]
sources:
  - title: "Merge queries (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/merge-queries-power-query"
  - title: "Import and shape data in Excel for Mac (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/import-and-shape-data-in-excel-for-mac-power-query"
---

# Power Query left outer and left anti joins

**Left Outer** retains every left row. **Left Anti** retains only those with no right match. In Power Query Editor, start with LeftTable and RightTable. A unique right key prevents row multiplication.

1. In both queries set **Key** to `Transform > Data Type > Text` before any conversion to number. Use `Transform > Format > Trim` to remove stray spaces.

2. Select LeftTable and choose `Home > Merge Queries ▾ > Merge Queries as New`. Pick RightTable below. Select **Key** in both previews. For composite keys select **Group** second on each side with Cmd-click (Windows Ctrl-click).
3. Set **Join Kind** to **Left Outer**, confirm, then click the double arrow on RightTable. Expand only **Value** and clear **Use original column name as prefix**.

![Match the left and right keys in the same order](./assets/joins.svg)

4. If expansion increases the row count, check for repeated right keys. Both a matched null and an absent key can produce `null`.

5. Merge the original queries again with **Left Anti**. Remove the nested column and use `Home > Close & Load`. Only keys absent from RightTable survive.

![A null field and an unmatched key are different cases](./assets/power-query-merge-audit.svg)
