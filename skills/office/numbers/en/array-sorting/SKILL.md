---
name: numbers-array-sorting
title: "SORT and SORTBY array order"
description: "Produce a sorted copy using an internal column, external key or sequence of tie-breakers."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["SORT", "SORTBY", "Dynamic Arrays"]
sources:
  - title: "SORT function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffaaecdc7c41/web"
  - title: "SORTBY function · Formulas and Functions Help · Apple Support"
    url: "https://support.apple.com/guide/functions/ffa929c15848/web"
  - title: "What’s new in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/whats-new-tan700f60676/mac"
---

# SORT and SORTBY array order

Produce a sorted copy using an internal column, external key or sequence of tie-breakers.

1. In Numbers 14.4 or later type `=SORT(A2:C20,3,-1)` in an empty area. It returns whole rows ordered by the third column while leaving the source in place.

2. The sort index counts from 1 inside the selected array. Order 1 is ascending, −1 descending. Exclude heading cells from the array.

3. The fourth argument defaults to FALSE for sorting rows. `=SORT(B2:G4,2,1,TRUE)` rearranges columns by the second row of that block.

![Source → A · B · C → 5 · 8 · 5 · Keys → Score ↓ → Name ↑ · Result → B · A · C → 8 · 5 · 5](./assets/diagram.svg)

4. Choose **SORTBY** for separate keys. `=SORTBY(A2:B20,C2:C20,-1,A2:A20,1)` orders by C descending then A ascending on ties. C stays outside the output.

5. Match every key to the source length. Reference the returned block with its starting address and `#`, for example `E2#`, to keep dependent ranges current.
