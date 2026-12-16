---
name: libreoffice-calc-dependent-lists
title: "Dependent drop-downs with INDIRECT"
description: "Resolve a parent selection into a named source range for each row."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Dependent Lists", "Named Ranges", "INDIRECT"]
sources:
  - title: "Criteria"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/12120100.html"
  - title: "Naming Cells"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/value_with_name.html"
  - title: "Spreadsheet Functions"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/04060109.html"
---

# Dependent drop-downs with INDIRECT

Create one named range per choice with `Sheet > Named Ranges and Expressions > Define`. Use valid names such as `Group_A` and `Group_B`.

1. In A2 use `Data > Validity` to offer those exact names. Each name must resolve to a single column or row of choices.

2. In B2 choose **Cell range**, enter `INDIRECT($A2)` as the source and show the selection list.

![A2 · Source · B2](./assets/calc-dependent-lists.svg)

3. Copy B2 down. The fixed column keeps A as the parent while the relative row advances to A3, A4 and beyond.

4. Changing A2 refreshes the choices without clearing a previous B2 value. Clear or revalidate the old choice when switching groups.
