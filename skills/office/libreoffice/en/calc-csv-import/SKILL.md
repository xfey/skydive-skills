---
name: libreoffice-calc-csv-import
title: "CSV encoding and fixed-width import"
description: "Choose decoding, split boundaries and column types before Calc converts data."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "CSV", "Character Set", "Fixed Width"]
sources:
  - title: "Importing and Exporting CSV Files"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/csv_files.html"
  - title: "Text to Columns"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/text2columns.html"
---

# CSV encoding and fixed-width import

Open a text file via `File > Open` with the Text CSV filter. The import preview reflects decoding and field settings.

1. Set **Character set** to match the file, often UTF-8. Language controls how decimal separators and dates are interpreted.

2. For delimited text choose the separator and string delimiter. Quoted separators remain inside their field.

![Decode · Split · Text](./assets/calc-csv-import.svg)

3. For **Fixed width**, click the preview ruler to add a boundary, drag to reposition it or double-click to remove it.

4. Select preview columns and set **Text** to retain leading zeros. For data already in one column use `Data > Text to Columns` with space to its right.
