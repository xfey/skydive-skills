---
name: libreoffice-calc-named-ranges
title: "Named ranges, expressions and scope"
description: "Define reusable references and control how copied formulas resolve them."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Named Ranges", "Scope", "Absolute References"]
sources:
  - title: "Define Names"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/04070100.html"
  - title: "Naming Cells"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/value_with_name.html"
  - title: "Addresses and References, Absolute and Relative"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/relativ_absolut_ref.html"
---

# Named ranges, expressions and scope

Choose `Sheet > Named Ranges and Expressions > Define` with the source cells selected.

1. Enter a name without spaces or cell-address ambiguity. Set document scope for all sheets or local scope for one sheet.

2. Use an absolute address such as `$Sheet1.$B$2:$B$100` for a fixed block. A relative expression depends on where it is evaluated.

![Name · Reference · Use](./assets/calc-named-ranges.svg)

3. Use the name in a formula such as `=SUM(Values_A)`. While editing a cell reference press `F4` to cycle through fixed rows and columns.

4. Open **Manage** in the same submenu to inspect or change the definition. Adjusting the address updates formulas using that name.
