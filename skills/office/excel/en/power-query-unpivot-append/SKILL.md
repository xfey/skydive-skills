---
name: excel-power-query-unpivot-append
title: "Power Query Unpivot Other Columns and Append Queries"
description: "Preserve key columns, convert variable headers to rows and append queries by column name."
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

# Power Query Unpivot Other Columns and Append Queries

**Unpivot Other Columns** keeps the selected keys and reshapes every other column into attribute–value pairs. In two source tables, SrcA and SrcB, use Group and ID as keys and month headers as attributes. Exclude totals.

1. From the report workbook on Windows use `Data > Get Data > From File > From Excel Workbook`. On Microsoft 365 for Mac **16.69+**, use `Data > Get Data (Power Query) > Excel Workbook`. Choose the source file, enable **Select multiple items** if shown, select both tables and click **Transform Data**. If importing one at a time, add the other via `Home > New Source` in the editor.
2. In each query, use **Applied Steps** to remove any automatic **Changed Type** step that strips leading zeros. Select **Group** and **ID** and set `Transform > Data Type > Text`. With both headers selected, choose `Transform > Unpivot Columns ▾ > Unpivot Other Columns`. Future month columns will join the same transformation.

![Each month header becomes a row while Group and ID stay fixed](./assets/unpivot.svg)

3. Rename **Attribute** to **Month** and **Value** to **Amount**. Set their types to **Text** and **Decimal Number** respectively. A null month value drops out during unpivot. A numeric zero survives.
4. Use `Home > Append Queries ▾ > Append Queries as New`. Choose **Two tables**, SrcA then SrcB. Columns align by header, and missing fields become `null`. Select **Three or more tables** to control the order of additional inputs.
5. Use **Append Queries** to extend the current query or **Append Queries as New** to keep both originals. Choose `Home > Close & Load`. After changing the source tables, save the source file and choose `Data > Refresh All`.

![Append aligns headers even when column order differs](./assets/append.svg)
