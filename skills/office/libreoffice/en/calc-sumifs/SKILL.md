---
name: libreoffice-calc-sumifs
title: "SUMIFS criteria and interval boundaries"
description: "Combine tests over aligned ranges and build dynamic comparison strings."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "SUMIFS", "Criteria", "Date Range"]
sources:
  - title: "SUMIFS function"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/func_sumifs.html"
  - title: "Addresses and References, Absolute and Relative"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/relativ_absolut_ref.html"
---

# SUMIFS criteria and interval boundaries

In `Insert > Function` select `SUMIFS`. The first argument is the sum range, followed by range and criterion pairs.

1. `=SUMIFS(C2:C99;A2:A99;E2;B2:B99;">0")` adds C only where A equals E2 and B is positive.

2. Keep every range the same size and aligned to the same first row. Anchor fixed source addresses before filling down.

![Test 1 · Test 2 · Sum](./assets/calc-sumifs.svg)

3. Build a comparison with `">="&F2`. For an exclusive upper bound add a second test on the same range with `"<"&G2`.

4. For timestamps use the next day as an exclusive upper limit to include times throughout the final day.
