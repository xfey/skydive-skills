---
name: libreoffice-calc-audit
title: "Detective arrows and recalculation"
description: "Follow formula dependencies and distinguish a normal refresh from a full one."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Detective", "Trace Precedents", "Recalculate Hard"]
sources:
  - title: "Detective"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/06030000.html"
  - title: "Recalculate"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/06080000.html"
  - title: "Recalculate hard"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/recalculate_hard.html"
---

# Detective arrows and recalculation

Select a formula and open `Tools > Detective`. Arrows point from input cells toward the results that use them.

1. **Trace Precedents** shows inputs. Repeat for another level. **Trace Dependents** works outward from a changed value.

2. Use **Trace Error** on an error result to locate its source. Remove all traces to clear the overlay without changing formulas.

![Precedent · Formula · Dependent](./assets/calc-audit.svg)

3. Check `Data > Calculate > AutoCalculate`. When disabled, changed inputs can leave earlier results visible until `F9`.

4. **Recalculate Hard** with `⌘⇧F9` (`Ctrl+Shift+F9`) forces every formula to recalculate even if its dependencies appear unchanged.
