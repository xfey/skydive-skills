---
name: numbers-excel-exchange
title: "Excel import and worksheet mapping"
description: "Map several Numbers tables to Excel worksheets and preserve unsupported outputs as values."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Excel", "XLSX", "Export To", "Worksheet"]
sources:
  - title: "Import an Excel or text file into Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/tan9f3c54bdc/mac"
  - title: "Export to other file formats in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/export-to-excel-or-another-file-format-tan3b922d4ad/15.4/mac/1.0"
  - title: "Create a snapshot of a table in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/create-a-snapshot-of-a-table-tandce4782b0/mac"
---

# Excel import and worksheet mapping

Map several Numbers tables to Excel worksheets and preserve unsupported outputs as values.

1. Choose `File > Open` (⌘O) and select an Excel workbook, or drag its .xlsx file onto Numbers. Read any conversion notices for affected formulas, fonts or charts.

2. For the return trip choose `File > Export To > Excel`. Keep the .numbers file as the editable source for controls, categories and freeform layout.

3. Choose one worksheet per sheet to keep neighboring tables together. Excel uses one grid per worksheet, so independent column widths or overlapping layout objects can translate differently.

![Numbers → 1 sheet → 3 tables · Per sheet → 1 worksheet → A · B · C · Per table → 3 worksheets → + summary](./assets/diagram.svg)

4. Choose one worksheet per table to isolate grids. Enable the optional summary worksheet for links to the individual tables. Three tables produce three data worksheets plus the optional index.

5. If a feature cannot round-trip, use `Edit > Copy Snapshot` on a duplicate sheet for visible results or ⇧⌘V for copied formula values. These copies give up live recalculation and interactive behavior.
