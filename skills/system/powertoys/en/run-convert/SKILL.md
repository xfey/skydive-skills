---
name: powertoys-run-convert
title: "Calculate and convert units in PowerToys Run"
description: "Evaluate expressions, convert dimensions and resolve regional number separators."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["PowerToys Run", "Calculator", "Unit Converter"]
sources:
  - title: "PowerToys Run · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/run"
---

# Calculate and convert units in PowerToys Run

Evaluate expressions, convert dimensions and resolve regional number separators.

1. Press **Alt+Space** and start with `=` to isolate **Calculator**. Try `= 2(3+4)` for implicit multiplication or `= sqrt(256)` for a root.

2. Use `ceil(2.3)`, `floor(2.3)` and `round(2.3)` for upward, downward and nearest-integer rounding respectively.

3. Use `%% 10 ft to m` for **Unit Converter**. The separator `in` also works. Use `sqm` for square metres when superscripts are awkward.

![Calculator — = 2(3+4) → 14 → Unit converter — %% 10 ft to m → Result — 3.048 m](./assets/diagram.svg)

4. Both plugins read regional number formats. Unit names and abbreviations stay in English even on a Chinese Windows desktop.

5. In **PowerToys Settings > PowerToys Run > Plugins > Calculator**, select the US number format option if pasted decimals use periods on a comma-decimal system.
