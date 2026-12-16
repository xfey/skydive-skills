---
name: libreoffice-writer-table-formulas
title: "Writer table formulas and cell references"
description: "Calculate across table cells with angle-bracket references and named tables."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "Table", "Formula Bar", "SUM"]
sources:
  - title: "Calculating Cell Totals in Tables"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/calculate_intable.html"
  - title: "Calculating Across Tables"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/calculate_multitable.html"
  - title: "Shortcut Keys for LibreOffice Writer"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/04/01020000.html"
---

# Writer table formulas and cell references

In a Writer table click the result cell and press `F2` or type `=` to open Writer’s formula bar.

1. Drag across source cells to insert a range. `=sum <A1:A4>` adds the first four values in column A.

2. Use angle brackets for individual addresses too, as in `=<B2>*<C2>`. Keep the result outside its own input range.

![Inputs · Formula · Result](./assets/writer-table-formulas.svg)

3. To refer to another table, click its cell while composing the formula. `<Table1.A1>` includes the table name before the dot.

4. Press Return to display the result. Reopen with `F2` to edit and use `Shift+F9` to recalculate the table.
