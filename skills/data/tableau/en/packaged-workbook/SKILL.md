---
name: tableau-packaged-workbook
title: "Workbook links and portable TWBX packages"
description: "Bundle local files and extracts and redirect published connections to local copies for offline use."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["TWB", "TWBX", "Local copy", "Hyper"]
sources:
  - title: "Tableau · Packaged Workbooks"
    url: "https://help.tableau.com/current/pro/desktop/en-us/save_savework_packagedworkbooks.htm"
  - title: "Tableau · Files Types and Folders"
    url: "https://help.tableau.com/current/pro/desktop/en-us/environ_filesandfolders.htm"
  - title: "Tableau · Replace Data Sources"
    url: "https://help.tableau.com/current/pro/desktop/en-us/connect_basic_replace.htm"
---

# Workbook links and portable TWBX packages

A `.twb` stores workbook definitions and connection references. A `.twbx` bundles the workbook with eligible local dependencies.

1. For offline access to a live database, right-click its source in the **Data** pane and choose **Extract Data**. Save the `.hyper` snapshot and ensure the workbook uses it.

2. For a published source choose **Create Local Copy** if available. Extract the copy unless it is already an extract. Use **Data → Replace Data Source** to redirect sheets to it, then close the unused published source.

![TWB · Local files · TWBX](./assets/controls.svg)

3. Choose **File → Save As** and the **Tableau Packaged Workbook** type. Local spreadsheets, extracts and supporting images can accompany the workbook.

4. A remaining live connection still needs access to its server. The package is a ZIP archive, so an included extract travels with its underlying records and can be unpacked.
