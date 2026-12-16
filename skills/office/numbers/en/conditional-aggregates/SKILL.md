---
name: numbers-conditional-aggregates
title: "SUMIFS and COUNTIFS criteria pairs"
description: "Align test ranges and construct numeric or text criteria from editable cells."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["SUMIFS", "COUNTIFS", "Conditions"]
sources:
  - title: "SUMIFS function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffa59150db/web"
  - title: "COUNTIFS function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffa5a400fc/web"
  - title: "Calculate values using data in table cells in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/mac"
---

# SUMIFS and COUNTIFS criteria pairs

Align test ranges and construct numeric or text criteria from editable cells.

1. Type `=` and select **SUMIFS** in the Functions Browser. Supply the sum range first, followed by alternating test ranges and conditions.

2. Use `=SUMIFS(C2:C30,A2:A30,E2,B2:B30,">=5")` to sum C only where A equals E2 and B is at least 5. All tests apply to the same record.

3. Build a changing threshold with `">="&F2`. Keep the operator in quotes and the reference outside so it follows changes to F2.

![A = K → K · M · K → 1 · 0 · 1 · B ≥ 5 → 3 · 6 · 8 → 0 · 1 · 1 · Both → 0 · 0 · 1 → Count = 1](./assets/diagram.svg)

4. For a count, omit the sum range and use `=COUNTIFS(A2:A30,E2,B2:B30,">="&F2)`. Equal-sized ranges must start and end on corresponding records.

5. Repeat the test range for bounds, for example `=COUNTIFS(B2:B30,">=5",B2:B30,"<10")`. This interval includes 5 and excludes 10.
