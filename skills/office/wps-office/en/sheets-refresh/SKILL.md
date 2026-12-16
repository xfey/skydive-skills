---
name: wps-office-sheets-refresh
title: "External range refresh and link scope"
description: "Choose automatic refresh timing and how a growing import affects nearby cells."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Refresh All", "Open", "Interval", "Insert rows"]
sources:
  - title: "WPS Sheets Data Import Guide"
    url: "https://help.wps.com/c/wps-sheets-import-analysis/2104459973991452673-wps-sheets-data-import-guide"
  - title: "WPS Sheets Data Range Properties Usage Guide"
    url: "https://help.wps.com/c/wps-sheets-import-analysis/2104459974255693826-wps-sheets-data-range-properties-usage-guide"
  - title: "Guide to Importing Data in WPS Sheets on Mac"
    url: "https://help.wps.com/c/wps-sheets-import-analysis/2120360702097833986-guide-to-importing-data-in-wps-sheets-on-mac"
---

# External range refresh and link scope

Select a connected cell in Spreadsheets and open `Data > Get Data > Data Range Properties`. Ordinary pasted cells have no refresh properties.

1. Windows supports `Get Data > From Web Link`. WPS for Mac supports file imports but omits website linking.

2. Refresh on open to retrieve the latest source once per session. Use timed refresh for repeated updates while the workbook stays open.

![Open · Interval · Insert rows](./assets/sheets-refresh.svg)

3. For growing results, inserting cells shifts only the affected block. Inserting whole rows also moves adjacent columns. Overwriting requires enough free space.

4. Use `Data > Refresh All` for an immediate reload. If the file moved, correct its path first. **Edit Links > Break Link** stops future linked updates.
