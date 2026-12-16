---
name: notion-csv-merge
title: "CSV import, column mapping and merge behavior"
description: "CSV rows become pages and columns become properties. Both import paths append records."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["UTF-8 CSV", "New database", "Merge with CSV"]
sources:
  - title: "Import data into Notion"
    url: "https://www.notion.com/help/import-data-into-notion"
---

# CSV import, column mapping and merge behavior

CSV rows become pages and columns become properties. Both import paths append records.

1. Use a UTF-8 file with headers in the first row and dates in `MM/DD/YYYY` order. Limits are 5 MB per file on Free and 50 MB on paid plans.

2. Choose `Settings → Import → CSV` or type `/csv`. Upload a file, choose a new database and location, then map columns to properties.

3. For an existing target open the full-page database → `••• → Merge with CSV`. Match headers to existing property names exactly and review the mapping.

![UTF-8 CSV — Rows + headers · New database — New properties · Merge with CSV — Append rows](./assets/diagram.svg)

4. Merge adds rows even when titles match. To avoid duplicates, exclude already imported rows from the incoming file. Use text for mixed values or codes with leading zeros.

5. A new import cannot recreate relations, formulas or rollups. When merging into an existing database you can map a column to an existing relation.
