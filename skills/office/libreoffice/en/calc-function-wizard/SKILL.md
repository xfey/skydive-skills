---
name: libreoffice-calc-function-wizard
title: "Function Wizard and nested arguments"
description: "Build expressions with range pickers and inspect intermediate results."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Function Wizard", "Nested Functions", "Arguments"]
sources:
  - title: "Function Wizard"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/04060000.html"
  - title: "Entering Formulas"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/formula_enter.html"
  - title: "Addresses and References, Absolute and Relative"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/relativ_absolut_ref.html"
---

# Function Wizard and nested arguments

Select the output cell and open `Insert > Function` with `⌘F2` (`Ctrl+F2`). For an existing formula, place the caret inside the function to edit.

1. Search by name or filter by category. Select a function to display its argument order and description, then proceed to the input fields.

2. Collapse a range field to select cells on the sheet. Expand it again to continue entering arguments.

![Function · Range · Structure](./assets/calc-function-wizard.svg)

3. Click the function button beside an argument to insert a nested function there. The structure view exposes the parent and its children.

4. Compare the current function result with the complete formula result to isolate an unexpected value, then confirm the formula.
