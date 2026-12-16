---
name: libreoffice-calc-advanced-filter
title: "Advanced Filter criteria grids"
description: "Express grouped AND and OR tests in a separate cell range."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Advanced Filter", "Criteria Range", "AND and OR"]
sources:
  - title: "Applying Advanced Filters"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/specialfilter.html"
  - title: "Advanced Filter"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/12040300.html"
  - title: "Options"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/12040201.html"
---

# Advanced Filter criteria grids

Copy the relevant source headers into an empty area. The labels in this criteria grid must match the originals.

1. Put conditions on one row to require all of them. Leave a field empty for no restriction in that row.

2. Place alternate combinations on successive rows. Repeat a header in two columns for two bounds on the same field.

![Row 1 · Row 2 · Result](./assets/calc-advanced-filter.svg)

3. Select the original data and choose `Data > More Filters > Advanced Filter`. Supply the criteria range including its header.

4. Omit unused blank criteria rows because an unrestricted alternative can match everything. Set a copy target for a separate result.
