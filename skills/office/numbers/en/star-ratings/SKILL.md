---
name: numbers-star-ratings
title: "Star ratings and numeric scores"
description: "Enter half stars, adjust several ratings together and aggregate the underlying scores."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Star Rating", "Half Stars", "AVERAGE"]
sources:
  - title: "Add controls to cells in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/add-checkboxes-and-other-controls-to-cells-tan2a2aa073d/mac"
  - title: "Format dates, currency, and more in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/format-dates-currency-and-more-tan23393f3a/15.4/mac/1.0"
---

# Star ratings and numeric scores

Enter half stars, adjust several ratings together and aggregate the underlying scores.

1. Select cells and choose `Format > Cell > Data Format > Star Rating`. Click the dots inside a selected cell to set its rating.

2. The scale runs from zero through five. Enter a half step such as `1.5` when two adjacent whole scores are too coarse.

3. Select multiple rating cells and press a digit from **0** to **5** to assign that score to the whole range.

![Range → 0 – 5 → Stars · Selection → 1.5 · 3.5 → Two scores · Average → 5 ÷ 2 → 2.5](./assets/diagram.svg)

4. Press **+** or **−** to raise or lower existing scores together while retaining differences within the scale.

5. A formula reads the numeric rating. Use `=AVERAGE(B2:B9)` in a Number cell to show a decimal mean. A score of zero participates in the average.
