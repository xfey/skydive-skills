---
name: excel-multi-criteria-lookup
title: "Look up a price by two keys and apply a quantity discount"
description: "Match a product and size with XLOOKUP or INDEX/MATCH, then find the nearest eligible discount tier."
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
---

# Look up a price by two keys and apply a quantity discount

Use **A2:C4** for product, size and unit price. Enter a product in **F2**, size in **G2** and order quantity in **H2**. Keep the three lookup ranges the same height.

1. In **I2** enter `=XLOOKUP(1,($A$2:$A$4=F2)*($B$2:$B$4=G2),$C$2:$C$4,"No match")`. Each comparison returns a column of TRUE and FALSE values. Multiplication produces 1 only where both tests pass. The first 1 wins.
2. For the same search with INDEX/MATCH use `=INDEX($C$2:$C$4,MATCH(1,($A$2:$A$4=F2)*($B$2:$B$4=G2),0))`. In Microsoft 365 press **Return** (Windows **Enter**). MATCH returns the relative row or `#N/A`.

![Only the second price row matches both Tee and size M](./assets/match.svg)

3. Put quantity floors **1, 10, 50** in **K2:K4** and rates **0%, 5%, 12%** in **L2:L4**. Select both columns including their headers, choose `Data > Sort` and sort by minimum quantity, **Smallest to Largest**.
4. Format **J2** as **Percentage** and enter `=XLOOKUP(H2,$K$2:$K$4,$L$2:$L$4,NA(),-1)`. The fifth argument `-1` accepts an exact or next smaller floor. **37** gets **5%**, **50** gets **12%**, and **0** returns `#N/A`. With ascending floors, `=INDEX($L$2:$L$4,MATCH(H2,$K$2:$K$4,1))` gives the same tiers.
5. In **M2** calculate `=IF(ISNUMBER(I2),ROUND(H2*I2*(1-J2),2),I2)`. For 37 medium tees at 20 each, the order total after discount is **703.00**.

![The 37-unit order falls between the 10 and 50 thresholds](./assets/tiers.svg)
