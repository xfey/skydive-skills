---
name: excel-power-query-locale-errors
title: "Power Query type conversion by locale and error isolation"
description: "Apply separate date and number locales and reference the converted query to isolate invalid rows."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Power Query, Using Locale, Keep Errors, date conversion]
sources:
  - title: "Set a locale or region for data (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/set-a-locale-or-region-for-data-power-query"
  - title: "Add or change data types (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/add-or-change-data-types-power-query"
  - title: "Remove or keep rows with errors (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/remove-or-keep-rows-with-errors-power-query"
---

# Power Query type conversion by locale and error isolation

**Using Locale** controls parsing for a single conversion step. Keep a row ID and raw text for diagnosis. Examples include `04/13/2026` in US format and `1.234,50` in German format.

1. In Power Query Editor delete the premature **Changed Type** step under **Applied Steps**. Duplicate both columns via `Add Column > Duplicate Column` and work on the copies.

2. Right-click the date copy and choose `Change Type > Using Locale`. Choose **Date** and **English (United States)**.
3. Repeat for the amount copy with **Decimal Number** and **German (Germany)**. A value of `1.234,50` now means 1234.50.

![Keep raw text beside the converted fields](./assets/power-query-locale-errors.svg)

4. Name the query **Parsed**. Right-click it in **Queries** and choose **Reference**. Name the new query **Exceptions**. Select both converted columns and choose `Home > Keep Rows > Keep Errors`.

5. Use the original text and ID to correct the source. Refresh. Inspect ambiguous dates such as `04/05/2026` separately, since a wrong locale may still yield a valid date.
