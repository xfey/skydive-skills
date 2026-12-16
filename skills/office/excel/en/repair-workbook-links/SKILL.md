---
name: excel-repair-workbook-links
title: "Workbook Links source replacement and external reference repair"
description: "Locate linked formulas, refresh their values and distinguish replacing a source from breaking a link."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [windows]
tags: [Workbook Links, Change Source, external references]
sources:
  - title: "Manage workbook links | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/manage-workbook-links"
  - title: "External References in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/examples/external-references.html"
---

# Workbook Links source replacement and external reference repair

An external reference combines a workbook, sheet and address, for example `='[Source.xlsx]Data'!$B$2`. In Excel for Windows, **Change source** redirects the workbook portion for all formulas linked to that file.

1. Use Ctrl+F and expand **Options**. Set **Within** to **Workbook**, **Look in** to **Formulas**, then **Find All** for `[Source.xlsx]`.

2. On Microsoft 365 for Windows choose `Data > Workbook Links` under **Queries & Connections**. Locate the old source by its path.
3. On that file choose `… > Change source` and browse to the replacement workbook. Older builds use `Data > Edit Links > Change Source`.

![Changing the file preserves the target cell](./assets/repair-workbook-links.svg)

4. Refresh the link and compare B2 in the source with a direct reference in the report. A changed sheet name needs a separate formula correction.

5. **Break links** converts linked formulas to current values. Use it only for a static copy. Also inspect `Formulas > Name Manager` for links stored in names.
