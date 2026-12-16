---
name: tableau-number-formats
title: "Custom number sections, zeros and null display"
description: "Format positive, negative and zero values separately and choose how nulls break a line."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Custom format", "Special Values", "Number Format"]
sources:
  - title: "Tableau · Format Numbers and Null Values"
    url: "https://help.tableau.com/current/pro/desktop/en-us/formatting_specific_numbers.htm"
  - title: "Tableau · Edit Default Settings and Properties for Fields"
    url: "https://help.tableau.com/current/pro/desktop/en-us/datafields_fieldproperties.htm"
  - title: "Tableau · Handling Null and Other Special Values"
    url: "https://help.tableau.com/current/pro/desktop/en-us/datafields_specialvalues.htm"
---

# Custom number sections, zeros and null display

Numeric formatting changes captions while preserving the values used in calculations and sorting.

1. For new placements right-click a measure and choose **Default Properties → Number Format**. For one view right-click a field, choose **Format** and set **Numbers** on the axis or pane.

2. Choose **Custom** and enter `#,##0;(#,##0);"—"`. The three sections format positives with grouping, negatives in parentheses and exact zeros as a dash.

![Positive · Negative · Zero](./assets/controls.svg)

3. `0` requires a digit and `#` suppresses optional digits. `0.0%` displays a fraction such as 0.125 as 12.5%. Locale affects separators.

4. A null does not use the zero section. Under **Special Values** for a continuous measure choose an indicator, a default position, or hidden marks with connected or broken lines.
