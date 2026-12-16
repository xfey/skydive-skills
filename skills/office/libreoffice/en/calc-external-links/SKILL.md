---
name: libreoffice-calc-external-links
title: "External data links and refresh"
description: "Import linked ranges, set refresh timing and repair a moved source."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "External Links", "Refresh", "Web Query"]
sources:
  - title: "Inserting External Data in Table (WebQuery)"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/webquery.html"
  - title: "Edit External Links"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/02180000.html"
  - title: "Referencing a Cell in Another Sheet"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/cellreferences.html"
---

# External data links and refresh

Select the upper-left destination cell and choose `Sheet > External Links` in Calc.

1. Enter a file path or URL and press Return. Select a named range from a spreadsheet or a detected HTML table.

2. Use the refresh interval in seconds for periodic imports. Keep room for the linked block to expand when source rows are added.

![Source · Range · Refresh](./assets/calc-external-links.svg)

3. Open `Edit > Links to External Files` to update a link, change its source or break the link and retain current data.

4. For a single live reference, type `=` in the destination, select a cell in the other open file and confirm to build the external formula.
