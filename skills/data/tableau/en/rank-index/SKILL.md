---
name: tableau-rank-index
title: "INDEX, ranking ties and late filters"
description: "Distinguish mark position from value rank and retain the full population for late comparisons."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["INDEX", "RANK", "RANK_DENSE", "Table calculation filter"]
sources:
  - title: "Tableau · Table Calculation Functions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/functions_functions_tablecalculation.htm"
  - title: "Tableau · Table Calculations"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_tablecalculations.htm"
  - title: "Tableau · Tableau's Order of Operations"
    url: "https://help.tableau.com/current/pro/desktop/en-us/order_of_operations.htm"
---

# INDEX, ranking ties and late filters

Position follows the displayed traversal. Ranking compares aggregate values within a partition.

1. Put members on **Rows**. Use **Analysis → Create Calculated Field** to create `INDEX()`. Place it on **Text** and set **Compute Using → Table (Down)** for 1-based positions.

2. `RANK(SUM([Value]),'desc')` gives 1, 2, 2, 4 for values 9, 7, 7, 3. `RANK_DENSE` gives 1, 2, 2, 3. Nulls receive no rank.

![INDEX() · RANK() · RANK_DENSE()](./assets/controls.svg)

3. Filter `RANK(SUM([Value])) <= [N]` to True to retain ties, or sort descending and filter `INDEX() <= [N]` to limit the number of marks.

4. On the filter pill choose **Specific Dimensions** under **Compute Using**. Address the member and partition by parent for a separate cutoff in each parent.
