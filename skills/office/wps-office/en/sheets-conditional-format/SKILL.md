---
name: wps-office-sheets-conditional-format
title: "Conditional formatting formulas and rule scope"
description: "Shade entire rows with a mixed reference and resolve overlapping rules."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Conditional Formatting", "Starting cell", "Next row", "Result"]
sources:
  - title: "WPS Sheets Conditional Formatting Feature Guide"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2104459958829043714-wps-sheets-conditional-formatting-feature-guide"
  - title: "How to highlight every other row in Excel?"
    url: "https://www.wps.com/academy/how-to-highlight-every-other-row-in-excel-quick-tutorials-1862340/"
---

# Conditional formatting formulas and rule scope

Select A2:F100 in Spreadsheets with A2 active and open `Home > Conditional Formatting > New Rule`. Choose the formula-based rule.

1. Enter `=AND(ISNUMBER($D2),$D2<0)` and choose a fill. The formula describes the top-left cell of the range.

2. The dollar sign fixes column D for all six cells. Row 2 is relative, so the next row tests D3. Locking both would test D2 everywhere.

![Starting cell · Next row · Result](./assets/sheets-conditional-format.svg)

3. Open **Manage Rules** to correct the applied range and move a more specific rule above a conflicting fill rule.

4. Use data bars for magnitude or icon sets for thresholds. Clearing rules removes dynamic effects while retaining underlying numbers.
