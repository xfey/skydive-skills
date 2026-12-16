---
name: excel-power-query-unpivot-append
title: "Unpivot monthly columns and append two branches"
description: "Turn two wide branch tables into a refreshable list of branch, SKU, month and amount in Power Query."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Power Query, Unpivot Other Columns, Append Queries, refresh, data cleaning]
sources:
  - title: "Unpivot columns (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/unpivot-columns-power-query"
  - title: "Append queries (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/append-queries-power-query"
  - title: "Import and shape data in Excel for Mac (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/import-and-shape-data-in-excel-for-mac-power-query"
  - title: "Unpivot Columns to Rows in Excel with Power Query | Leila Gharani"
    url: "https://www.xelplus.com/excel-powerquery-transpose-unpivot/"
---

# Unpivot monthly columns and append two branches

A separate workbook contains two Excel tables, **East** and **West**. Both start with **Branch** and **SKU**, followed by month headers such as **2026-01**. Store SKUs as text in the source and exclude any Total column.

1. From the report workbook on Windows use `Data > Get Data > From File > From Excel Workbook`. On Microsoft 365 for Mac **16.69+**, use `Data > Get Data (Power Query) > Excel Workbook`. Choose the source file, enable **Select multiple items** if shown, select both tables and click **Transform Data**. If importing one at a time, add the other via `Home > New Source` in the editor.
2. In each query, use **Applied Steps** to remove any automatic **Changed Type** step that strips leading zeros. Select **Branch** and **SKU** and set `Transform > Data Type > Text`. With both headers selected, choose `Transform > Unpivot Columns ▾ > Unpivot Other Columns`. Future month columns will join the same transformation.

![Each month header becomes a row while Branch and SKU stay fixed](./assets/unpivot.svg)

3. Rename **Attribute** to **Month** and **Value** to **Amount**. Set their types to **Text** and **Decimal Number** respectively. A null month value drops out during unpivot. A numeric zero survives.
4. From East choose `Home > Append Queries ▾ > Append Queries as New`. Select **Two tables**, East then West. Append matches headers by name. A stray second amount column with nulls means the names differ.
5. Name the result **Sales**, then choose `Home > Close & Load`. After adding a month inside the source tables, save the source workbook and use `Data > Refresh All` in the report.

![East and West stack vertically even when their columns are in different orders](./assets/append.svg)
