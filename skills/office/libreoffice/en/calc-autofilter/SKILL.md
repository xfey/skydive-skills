---
name: libreoffice-calc-autofilter
title: "AutoFilter lists and visible rows"
description: "Combine column selections and calculate a visible subtotal."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "AutoFilter", "Visible Rows", "SUBTOTAL"]
sources:
  - title: "Applying AutoFilter"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/autofilter.html"
  - title: "AutoFilter"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/12040100.html"
---

# AutoFilter lists and visible rows

Select the header and data, then choose `Data > AutoFilter` or press `⌘⇧L` (`Ctrl+Shift+L`).

1. Open a header arrow, search the values and tick the entries to keep. Multiple checked values in a column are alternatives.

2. Apply another column filter to narrow the visible records. Only rows matching both columns remain visible.

![One column · Second column · Visible sum](./assets/calc-autofilter.svg)

3. Use `=SUBTOTAL(9;B2:B100)` outside the data to sum filtered results. Function code `109` also excludes manually hidden rows.

4. Select all values to clear one field or use `Data > More Filters > Reset Filter` to restore all rows.
