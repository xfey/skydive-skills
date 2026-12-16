---
name: numbers-spilled-arrays
title: "Spilled arrays, FILTER and UNIQUE"
description: "Return a variable-sized block from one formula and reference the full result with #."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Spilled Arrays", "FILTER", "UNIQUE", "XLOOKUP"]
sources:
  - title: "What’s new in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/whats-new-tan700f60676/mac"
  - title: "FILTER function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffa43c4aa6ee/web"
  - title: "UNIQUE function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffac78ffce8b/web"
  - title: "XLOOKUP function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffa6df8dc1ac/web"
---

# Spilled arrays, FILTER and UNIQUE

Return a variable-sized block from one formula and reference the full result with #.

1. In Numbers 14.4 or later select an empty body cell, for example E2, and type `=UNIQUE(A2:A20)`. Distinct values spill from that cell into neighboring cells.

2. Edit the formula at its starting cell. Leave room below and to the right within the same table. Move obstructing values or add body rows and columns if the result cannot fit.

3. In another column enter `=SORT(E2#)`. The spilled range operator follows the entire result when its size changes. Keep the second formula outside that output.

![Input → A · B · A → 3 rows · E2 → UNIQUE → A · E2# → E2:E3 → A · B](./assets/diagram.svg)

4. Use `=FILTER(A2:C20,C2:C20>0,"—")` to return all three columns for rows passing the test. The condition gives one decision per row. No matches return the dash.

5. For a multi-column match use `=XLOOKUP(F2,A2:A20,B2:D20)` in an open area. One matched key can return three adjacent values. Leave all three cells available.
