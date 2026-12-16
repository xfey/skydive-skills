---
name: excel-utf8-csv-identifiers
title: "UTF-8 CSV import and text column type control"
description: "Set File Origin and disable automatic type conversion to preserve Chinese text, leading zeros and long identifiers."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [UTF-8, CSV, Power Query, leading zeros, text import]
sources:
  - title: "Opening CSV UTF-8 files correctly in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/opening-csv-utf-8-files-correctly-in-excel"
  - title: "Keeping leading zeros and large numbers | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/keeping-leading-zeros-and-large-numbers"
  - title: "Import and shape data in Excel for Mac (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/import-and-shape-data-in-excel-for-mac-power-query"
---

# UTF-8 CSV import and text column type control

CSV files do not carry Excel column types. For `00107,杭州,123456789012345678`, import both identifiers as text before type inference. Changing a rounded number to text cannot restore digits.

1. Use `Data > Get Data > From File > From Text/CSV` on Windows or `Data > Get Data (Power Query) > Text/CSV` on Mac.

2. Set **File Origin** to **65001: Unicode (UTF-8)** and **Delimiter** to **Comma**. The preview should show 杭州 in one column.
3. Where available set **Data Type Detection** to **Do not detect data types**. Choose **Transform Data**.

![Encoding and data type solve different problems](./assets/utf8-csv-identifiers.svg)

4. Remove an automatic **Changed Type** step under **Applied Steps** if present. Select each ID column and set `Transform > Data Type > Text`. Set any amount columns to **Decimal Number**.

5. Use `Home > Close & Load`. Check the account with `=LEN(C2)` (18). A UTF-8 BOM can help Excel detect encoding on open, but IDs still need text import.
