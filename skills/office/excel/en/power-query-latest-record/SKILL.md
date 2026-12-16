---
name: excel-power-query-latest-record
title: "Power Query Group By and sorted record selection"
description: "Use All Rows and Table.Sort to keep an entire record per key and resolve tied timestamps."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Power Query, Group By, All Rows, Table.Sort, deduplication]
sources:
  - title: "Group rows of data (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/group-rows-of-data-power-query"
  - title: "Add a custom column (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/add-a-custom-column-power-query"
  - title: "Import and shape data in Excel for Mac (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/import-and-shape-data-in-excel-for-mac-power-query"
---

# Power Query Group By and sorted record selection

**Group By > All Rows** retains the source columns inside a nested table for each key. In Power Query Editor (Microsoft 365 for Mac 16.69+ or Windows), use Key, Updated, Seq and Status. Seq breaks ties within a key.

1. Set Updated to **Date/Time** and Seq to **Whole Number** via `Transform > Data Type`. Filter out missing timestamps.

2. Choose `Home > Group By`. Group on Key, name the output **History** and choose **All Rows**.
3. Use `Add Column > Custom Column`. Name it **Latest** and enter `Table.Sort([History],{{"Updated",Order.Descending},{"Seq",Order.Descending}}){0}`.

![Two updates at 10:30 resolve by sequence](./assets/power-query-latest-record.svg)

4. The M expression takes record zero after sorting each group. Expand Latest with the double arrow, selecting Updated, Seq and Status together.

5. Remove History, restore the expanded types and choose `Home > Close & Load`. A later row now replaces the entire old record on refresh.
