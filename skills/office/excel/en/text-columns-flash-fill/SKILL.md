---
name: excel-text-columns-flash-fill
title: "Text to Columns and pattern-based Flash Fill"
description: "Configure delimiters and text types in the wizard, then infer new output from adjacent examples."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Text to Columns, Flash Fill, delimiters, leading zeros]
sources:
  - title: "Split text into different columns with the Convert Text to Columns Wizard | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/get-started/split-text-into-different-columns-with-the-convert-text-to-columns-wizard"
  - title: "Using Flash Fill in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/using-flash-fill-in-excel"
  - title: "Text to Columns in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/examples/text-to-columns.html"
  - title: "Flash Fill in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/examples/flash-fill.html"
---

# Text to Columns and pattern-based Flash Fill

**Text to Columns** splits by delimiter or fixed width. **Flash Fill** infers a pattern from examples. For a delimited string such as `AA|0012|X` in A2:A100, leave B:E empty to preserve the input.

1. Select A2:A100 and choose `Data > Text to Columns > Delimited > Next`.

2. Clear other delimiters and check **Other**. Type `|`. Leave **Treat consecutive delimiters as one** off so a missing middle field keeps its slot.
3. Click **Next**. Select the second preview column, choose **Text** and set **Destination** to `$B$2`. Click **Finish**.

![Column C retains every leading zero](./assets/text-columns-flash-fill.svg)

4. Type `0012-AA` in E2. Give a second example in E3 using that row’s data. Select E4 and choose `Data > Flash Fill` (Control+E on Mac, Ctrl+E on Windows).

5. Inspect rows with empty IDs. Flash Fill writes constants. For a live result use `=IF(C2="","",C2&"-"&B2)` instead.
