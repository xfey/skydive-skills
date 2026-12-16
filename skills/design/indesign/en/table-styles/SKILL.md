---
name: indesign-table-styles
title: "Text conversion, table styles and alternating fills"
description: "Parse delimiters into cells and coordinate regional styling with row or column patterns."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Convert Text to Table", "Table Styles", "Cell Styles", "Alternating Fills"]
sources:
  - title: "Create and import tables"
    url: "https://helpx.adobe.com/indesign/desktop/add-tables-and-data/create-tables/create-and-import-tables.html"
  - title: "Define and apply table and cell styles"
    url: "https://helpx.adobe.com/indesign/desktop/add-tables-and-data/table-and-cell-styles/table-and-cell-styles.html"
  - title: "Add alternating strokes and fills"
    url: "https://helpx.adobe.com/indesign/desktop/add-tables-and-data/strokes-and-fills/add-alternating-strokes-fills.html"
  - title: "Override table style"
    url: "https://helpx.adobe.com/indesign/desktop/add-tables-and-data/table-and-cell-styles/override-table-style.html"
---

# Text conversion, table styles and alternating fills

A table style assigns regional cell styles. A cell style can supply a paragraph style for its contents.

1. **Convert.** Select delimited text and choose `Table > Convert Text to Table`. Set Tab as column separator and Paragraph as row separator. If both separators are the same, specify the column count.

2. **Cell definitions.** Open `Window > Styles > Cell Styles`. Define paragraph style, insets, strokes and fill for each role. Leave fill ignored where table banding should show through.

![Delimited text · Tabs separate columns · Styled table · Header cells and alternating body fills](./assets/table-styles.svg)

3. **Map.** In `Window > Styles > Table Styles` create a table style. Assign cell styles to header, footer, body and edge columns. Apply with the cursor inside the table.

4. **Pattern.** Use `Table > Table Options > Alternating Fills`. Set first and next run lengths to 1 for stripes. Alternating Row Strokes and Alternating Column Strokes control rules separately. Clear local overrides that mask the pattern.
