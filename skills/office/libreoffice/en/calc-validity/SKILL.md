---
name: libreoffice-calc-validity
title: "Validity criteria and error actions"
description: "Restrict typed input, show choices and locate existing violations."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Validity", "Selection List", "Invalid Data"]
sources:
  - title: "Validity of Cell Contents"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/validity.html"
  - title: "Criteria"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/12120100.html"
  - title: "Error Alert"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/12120300.html"
---

# Validity criteria and error actions

Select the input cells and open `Data > Validity`. The rule is stored with each cell.

1. Choose a numeric, date or text-length test and set its bounds. Configure whether empty cells are allowed separately.

2. Choose a list for literal entries or **Cell range** for a source column. Enable **Show selection list** to expose the arrow.

![Criteria · Input · Stop](./assets/calc-validity.svg)

3. Supply an input hint and enable the error alert. **Stop** rejects invalid typing, while warnings can allow an override.

4. Pasting can bypass entry checks. Use `Tools > Detective > Mark Invalid Data` to circle cells that fail their current rules.
