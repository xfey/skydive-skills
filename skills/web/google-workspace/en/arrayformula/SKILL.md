---
name: gws-arrayformula
title: "ARRAYFORMULA and expanding results"
description: "Compute a whole output column from aligned ranges and clear blocked spill areas."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sheets", "ARRAYFORMULA", "Spill"]
sources:
  - title: "ARRAYFORMULA"
    url: "https://support.google.com/docs/answer/3093275?hl=en"
---

# ARRAYFORMULA and expanding results

**Sheets → C2 → formula bar**

- With quantities in A and rates in B, enter `=ARRAYFORMULA(A2:A100*B2:B100)` once. Row 2 multiplies A2 by B2 and row 100 uses A100 and B100.

- For blank input rows use `=ARRAYFORMULA(IF(A2:A100="","",A2:A100*B2:B100))` to suppress zeroes when A is empty.

- Align the first and last rows of both inputs. An open-ended range such as `A2:A` also reserves output through the bottom of the sheet.

![Row / A / B / C = A × B · 2 / 3 / 4 / 12 · 3 / 5 / 2 / 10 · 4 / — / 7 / ""](./assets/diagram.svg)

- Only C2 holds the formula. A visually empty result of `""` still occupies a cell in the array. Edit C2 to change the calculation.

- For `#REF!` read the overwrite warning. Move existing values out of C3:C100 or unmerge cells in the output region.

- `FILTER`, `SORT` and `UNIQUE` already return expanding arrays. Wrapping `SUM` alone in ARRAYFORMULA still gives one aggregate.
