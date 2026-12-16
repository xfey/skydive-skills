---
name: libreoffice-calc-freeze-split
title: "Frozen headers and split panes"
description: "Keep headings visible or scroll distant regions independently."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Freeze Rows and Columns", "Split Window", "Panes"]
sources:
  - title: "Freezing Rows or Columns as Headers"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/line_fix.html"
  - title: "Printing Rows or Columns on Every Page"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/print_title_row.html"
---

# Frozen headers and split panes

Select the cell immediately below and to the right of the headers to keep visible.

1. Choose `View > Freeze Rows and Columns`. Selecting C3 pins rows 1–2 and columns A–B.

2. Use `View > Freeze Cells` for only the first row or column. Toggle freezing off before moving the boundary.

![Cell C3 · Freeze · Split](./assets/calc-freeze-split.svg)

3. Choose `View > Split Window` to scroll separate panes. Drag the bars to change the division or toggle the command to remove them.

4. Split and freeze are mutually exclusive. Printed titles are configured separately under `Format > Print Ranges > Edit`.
