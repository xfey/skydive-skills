---
name: numbers-delimited-import
title: "CSV and TSV delimiter and decimal handling"
description: "Repair split fields, quoted text and regional number interpretation before editing."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["CSV", "TSV", "Adjust Import Settings", "Text Qualifier", "Language & Region"]
sources:
  - title: "Import an Excel or text file into Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/tan9f3c54bdc/mac"
  - title: "Format a spreadsheet for another language in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/tan3013d2eb5/mac"
  - title: "Format dates, currency, and more in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/format-dates-currency-and-more-tan23393f3a/15.4/mac/1.0"
---

# CSV and TSV delimiter and decimal handling

Repair split fields, quoted text and regional number interpretation before editing.

1. Open the text file with Numbers. Before editing the imported table click it and choose `Format > Table > Adjust Import Settings > Delimited`. Editing disables this adjustment.

2. Under **Separate Values Using** choose comma for CSV, tab for TSV or enter a custom delimiter. Multiple checked separators split fields at any selected character.

3. Set **Text Qualifier** to match the file’s quotes so embedded delimiters stay inside a field. Leave **Treat consecutive delimiters as one** off when adjacent delimiters represent empty cells.

![Raw → "A,B",12 → CSV · Qualifier → "…" → A,B · 12 · Region → 12.5 → 12,5](./assets/diagram.svg)

4. Fix garbled characters with **Text Encoding** and click **Update Table**. For decimal-comma data use the actual field delimiter, often a semicolon, to keep `12,5` together.

5. Check `File > Advanced > Language & Region` for decimal and grouping conventions. Changing region affects numeric presentation. Reopen the source to repair fields already split into columns.
