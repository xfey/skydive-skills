---
name: numbers-lookup
title: "XLOOKUP and two-way INDEX with MATCH"
description: "Choose match direction, handle missing keys and resolve row and column positions separately."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["XLOOKUP", "INDEX", "MATCH", "Exact Match"]
sources:
  - title: "XLOOKUP function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffa6df8dc1ac/web"
  - title: "INDEX function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffa59b4edb/web"
  - title: "MATCH function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffa59a83d3/web"
---

# XLOOKUP and two-way INDEX with MATCH

Choose match direction, handle missing keys and resolve row and column positions separately.

1. Type `=` and double-click **XLOOKUP** in the Functions Browser. Use `=XLOOKUP(E2,A2:A20,B2:B20,"—")` to search A and return the aligned value from B.

2. The fourth argument handles missing keys. Match type 0 is exact by default. Use −1 for exact or next smaller and 1 for exact or next larger.

3. To return the last duplicate set search type to −1, as in `=XLOOKUP(E2,A2:A20,B2:B20,"—",0,-1)`. Binary modes 2 and −2 require ascending and descending order respectively.

![Search → A2:A5 → K · M · P · T · MATCH → P → 3 · INDEX → B2:B5 → B4](./assets/diagram.svg)

4. `=MATCH(E2,A2:A20,0)` returns a one-based position within the range. Pass that position to `=INDEX(B2:B20,MATCH(E2,A2:A20,0))` for the value.

5. For two dimensions use `=INDEX(B2:D20,MATCH(F2,A2:A20,0),MATCH(G2,B1:D1,0))`. Keep the row and column labels outside the return rectangle.
