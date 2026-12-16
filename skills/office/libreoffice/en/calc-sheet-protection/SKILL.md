---
name: libreoffice-calc-sheet-protection
title: "Editable cells and sheet protection"
description: "Separate cell locks, hidden formulas and workbook structure protection."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Cell Protection", "Protect Sheet", "Spreadsheet Structure"]
sources:
  - title: "Protecting Cells from Changes"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/cell_protect.html"
  - title: "Unprotecting Cells"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/cell_unprotect.html"
---

# Editable cells and sheet protection

Select cells intended for input and open `Format > Cells > Cell Protection`.

1. Clear **Protected** for the input range. Other cells retain their default protected flag.

2. For calculated cells keep protection on and optionally enable **Hide formula** to conceal the expression while showing the result.

![Inputs · Formulas · Protect Sheet](./assets/calc-sheet-protection.svg)

3. Apply `Tools > Protect Sheet` and choose allowed actions. The cell flags take effect at this point. A password can restrict removal.

4. `Tools > Protect Spreadsheet Structure` separately restricts sheet-level changes such as insertion and deletion. Neither setting encrypts the file.
