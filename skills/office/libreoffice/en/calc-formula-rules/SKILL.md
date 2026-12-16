---
name: libreoffice-calc-formula-rules
title: "Formula-based conditional formatting"
description: "Anchor the test column while formatting entire matching rows."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Formula is", "Mixed References", "COUNTIF"]
sources:
  - title: "Applying Conditional Formatting"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/cellstyle_conditional.html"
  - title: "Conditional Formatting - Formula is"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/05120200.html"
  - title: "Addresses and References, Absolute and Relative"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/relativ_absolut_ref.html"
---

# Formula-based conditional formatting

Select `A2:F100` with A2 as the starting cell and open `Format > Conditional > Condition`.

1. Choose **Formula is**. Enter `$C2>0` and assign a style. A true result applies the style to the evaluated cell.

2. The dollar sign fixes column C across the entire width. Relative row 2 advances once per row, so every cell in row 3 tests C3.

![Range · Test · Next row](./assets/calc-formula-rules.svg)

3. Use `$C2>$H$1` to share a fixed threshold. Writing `$C$2` instead would make every row depend on one value.

4. For duplicates excluding blanks use `AND($C2<>"";COUNTIF($C$2:$C$100;$C2)>1)`. Keep the counting range absolute.
