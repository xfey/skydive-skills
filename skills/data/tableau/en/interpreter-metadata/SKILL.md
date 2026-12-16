---
name: tableau-interpreter-metadata
title: "Data Interpreter and metadata inspection"
description: "Isolate file tables, adjust detected ranges and correct inferred types before building a view."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Data Interpreter", "Subtables", "Data types"]
sources:
  - title: "Tableau · Clean Your Data with Data Interpreter"
    url: "https://help.tableau.com/current/pro/desktop/en-us/data_interpreter.htm"
  - title: "Tableau · Data Source Page"
    url: "https://help.tableau.com/current/pro/desktop/en-us/environment_datasource_page.htm"
  - title: "Tableau · Data Types"
    url: "https://help.tableau.com/current/pro/desktop/en-us/datafields_typesandroles_datatypes.htm"
---

# Data Interpreter and metadata inspection

Data Interpreter can bypass title rows, footers and blank cells without editing the source file.

1. Connect to a supported spreadsheet and select **Use Data Interpreter** in the left pane of **Data Source**. The setting applies across that connection.

2. Open **Review the results**. Use the key in the results workbook to distinguish detected headers, data and ignored cells.

![Raw sheet · Detected range · Metadata](./assets/controls.svg)

3. Drag a detected subtable to the canvas. Use **Edit Found Table** to move its first or last cell if detection included a totals row.

4. Switch to the metadata grid to compare source and field names. Click a type icon to set codes to **String** or timestamps to **Date & Time** before extracting.
