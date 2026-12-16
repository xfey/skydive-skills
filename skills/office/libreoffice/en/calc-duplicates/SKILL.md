---
name: libreoffice-calc-duplicates
title: "Duplicate detection and unique extracts"
description: "Control which fields define a duplicate and preserve a source range."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Duplicates", "Unique Rows", "Standard Filter"]
sources:
  - title: "Handle Duplicate Records"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/HandleDuplicateRecords.html"
  - title: "Removing Duplicate Values"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/remove_duplicates.html"
---

# Duplicate detection and unique extracts

Select the data and open `Data > Duplicates`. Standard Filter also supports extracting unique rows.

1. Choose whether to compare rows or columns. Mark the header to exclude it from the comparison.

2. Select just the key fields for matching. Ignored fields can differ even when two records count as duplicates.

![Compare · Key · Action](./assets/calc-duplicates.svg)

3. Select duplicates to inspect the matches before using the remove action. Removal changes the selected data.

4. To extract unique values, select one column and choose `Data > More Filters > Standard Filter`. Set the value to **Not Empty**, enable **No duplications** and copy the results to an empty range.
