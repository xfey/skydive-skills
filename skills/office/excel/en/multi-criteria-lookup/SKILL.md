---
name: excel-multi-criteria-lookup
title: "Multi-criteria lookups and approximate matches with XLOOKUP and INDEX/MATCH"
description: "Multiply Boolean arrays for exact matches and set XLOOKUP’s match mode for lower or upper bounds."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [XLOOKUP, INDEX, MATCH, multiple criteria, approximate match]
sources:
  - title: "XLOOKUP function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/xlookup-function"
  - title: "XLOOKUP with multiple criteria - Excel formula | Exceljet"
    url: "https://exceljet.net/formulas/xlookup-with-multiple-criteria"
  - title: "INDEX and MATCH with multiple criteria - Excel formula | Exceljet"
    url: "https://exceljet.net/formulas/index-and-match-with-multiple-criteria"
  - title: "XLOOKUP basic approximate match - Excel formula | Exceljet"
    url: "https://exceljet.net/formulas/xlookup-basic-approximate-match"
  - title: "Keyboard shortcuts in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/excel/keyboard-shortcuts-in-excel"
---

# Multi-criteria lookups and approximate matches with XLOOKUP and INDEX/MATCH

**Exact match** uses parallel key ranges A2:A4 and B2:B4, criteria F2 and G2 and results C2:C4. **Approximate match** uses one numeric lookup value in H2 and a separate threshold table.

1. In **I2** enter `=XLOOKUP(1,($A$2:$A$4=F2)*($B$2:$B$4=G2),$C$2:$C$4,"No match")`. Each comparison returns a column of TRUE and FALSE values. Multiplication produces 1 only where both tests pass. The first 1 wins. Set the sixth XLOOKUP argument to `-1` to search from the last row instead.
2. Use `=INDEX($C$2:$C$4,MATCH(1,($A$2:$A$4=F2)*($B$2:$B$4=G2),0))` for the same result. MATCH returns a relative position or `#N/A`. While editing a reference use Cmd+T (Windows F4) to cycle the anchors.

![The product of both Boolean tests is 1 only in the second row](./assets/match.svg)

3. For interval matching, put lower bounds **1, 10, 50** in K2:K4 and results **0%, 5%, 12%** in L2:L4. For MATCH with mode 1, sort both columns together using `Data > Sort > Smallest to Largest` on the bounds.
4. In J2 use `=XLOOKUP(H2,$K$2:$K$4,$L$2:$L$4,NA(),-1)`. Match mode `-1` takes an exact or next smaller key. Use `1` for upper bounds and `0` for exact matches only.
5. With ascending lower bounds, `=INDEX($L$2:$L$4,MATCH(H2,$K$2:$K$4,1))` returns 5% for 37 and 12% for 50. A value below the first bound returns `#N/A`. MATCH and XLOOKUP use different signs for this mode.

![The largest lower bound at or below 37 is 10](./assets/tiers.svg)
