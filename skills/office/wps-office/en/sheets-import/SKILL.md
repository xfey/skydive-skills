---
name: wps-office-sheets-import
title: "Import text files and worksheet data"
description: "Choose encoding, delimiters and source fields before loading a range."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Get Data", "Encoding", "Delimiter", "Text"]
sources:
  - title: "WPS Sheets Data Import Guide"
    url: "https://help.wps.com/c/wps-sheets-import-analysis/2104459973991452673-wps-sheets-data-import-guide"
  - title: "Guide to Importing Data in WPS Sheets on Mac"
    url: "https://help.wps.com/c/wps-sheets-import-analysis/2120360702097833986-guide-to-importing-data-in-wps-sheets-on-mac"
  - title: "WPS Sheets Data Range Properties Usage Guide"
    url: "https://help.wps.com/c/wps-sheets-import-analysis/2104459974255693826-wps-sheets-data-range-properties-usage-guide"
---

# Import text files and worksheet data

Select the top-left destination in Spreadsheets and open `Data > Get Data > Import Data`. Choose **Open Data File Directly** for a local source.

1. For CSV or TXT, match the encoding to the file. Garbled Chinese usually points to a mismatch between UTF-8 and a legacy code page.

2. If the preview shows a single wide column, change the delimiter to comma or Tab. For IDs choose text before loading where column types are offered.

![Encoding · Delimiter · Text](./assets/sheets-import.svg)

3. For an ET or XLSX file select the source table and tick the fields to import. Leave room below and to the right of the destination.

4. For a connected range use `Data > Refresh All` to reload the source. A static copy has no connection to refresh.
