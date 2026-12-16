---
name: libreoffice-calc-print-ranges
title: "Print ranges and Page Break preview"
description: "Define printable blocks, repeat headings and move page boundaries."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Print Ranges", "Page Break Preview", "Repeated Rows"]
sources:
  - title: "Using Print Ranges on a Spreadsheet"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/printranges.html"
  - title: "Printing Rows or Columns on Every Page"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/print_title_row.html"
  - title: "Defining Number of Pages for Printing"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/print_exact.html"
---

# Print ranges and Page Break preview

Select the cells to print and choose `Format > Print Ranges > Define` in Calc.

1. Define replaces the previous range on that sheet. Use **Add** for another block that prints separately.

2. Choose **Edit** to specify repeated rows such as `$1:$2` or columns such as `$A:$B`. Screen freezing has no print effect.

![Define · Repeat · Page Break](./assets/calc-print-ranges.svg)

3. Open `View > Page Break` to see page numbers and boundary lines. Drag internal boundaries to redistribute cells across pages.

4. Adjust scaling under `Format > Page Style > Sheet`. Limiting width to one page while leaving height free allows long sheets to continue downward.
