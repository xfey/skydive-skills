---
name: numbers-pivot-calculations
title: "Pivot summaries, percentages and running totals"
description: "Separate the aggregation function from the denominator, accumulation order or comparison base."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Summarize by", "Show as", "Running Total In", "Difference From"]
sources:
  - title: "Change how pivot table data is sorted, grouped, and more in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/change-pivot-table-data-sorted-grouped-tan60cc92dcc/15.4/mac/1.0"
  - title: "Calculate values using data in table cells in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/mac"
  - title: "Create a snapshot of a table in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/create-a-snapshot-of-a-table-tandce4782b0/mac"
---

# Pivot summaries, percentages and running totals

Separate the aggregation function from the denominator, accumulation order or comparison base.

1. Under `Organize > Pivot Options > Values`, click **Edit details** beside the measure. **Summarize by** chooses the function, for example Sum or Average.

2. Use **Show as** for the second calculation. A percentage of Grand Total divides by the overall result. Use a percentage of Row Total for shares across a row or Column Total for shares down a column.

3. For a 20 subtotal, a grand total of 100 gives 20%, a row total of 40 gives 50% and a column total of 80 gives 25%. Percentage cell formatting alone cannot choose the denominator.

![Values → 20 · 30 · 50 → Sum = 100 · Grand total → 20% · 30% → 50% · Running → 20 → 50 → → 100](./assets/diagram.svg)

4. Choose **Running Total In** or **% of Running Total In**, then specify the field to accumulate along. Sort time groups chronologically before reading the progression.

5. For a difference from a chosen base, use `Edit > Copy Snapshot`, paste and add a comparison column. With amounts in B use `=B3-B2` for consecutive rows or `=B3-$B$2` for a fixed base.
