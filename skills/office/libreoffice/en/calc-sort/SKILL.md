---
name: libreoffice-calc-sort
title: "Multi-key sorting and natural order"
description: "Keep records together while sorting by several fields or embedded digits."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Sort", "Sort Keys", "Natural Sort"]
sources:
  - title: "Sorting Data"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/database_sort.html"
  - title: "Sort Criteria"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/12030100.html"
  - title: "Sort Options"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/12030200.html"
---

# Multi-key sorting and natural order

Select the full data rectangle and choose `Data > Sort`. Include all columns that belong to each record.

1. Set the direction for row or column records. Mark the header so it stays outside the sorted values.

2. Choose the primary field and ascending or descending order. Each subsequent key breaks ties left by earlier keys.

![Key 1 · Key 2 · Natural sort](./assets/calc-sort.svg)

3. Enable natural sorting under options to put `A2` before `A10`. Locale and case settings also affect text order.

4. Specify a copy destination to keep the original order available. Choose an empty area large enough for the whole result.
