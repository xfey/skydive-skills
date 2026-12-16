---
name: numbers-conditional-highlighting
title: "Conditional highlighting and rule priority"
description: "Compare cells with moving thresholds, prioritize overlapping matches and reuse rule sets."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Conditional Highlighting", "Cell Reference", "Combine Rules"]
sources:
  - title: "Use cell conditions in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/highlight-cells-tan93f5de5c3/mac"
  - title: "Format dates, currency, and more in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/format-dates-currency-and-more-tan23393f3a/15.4/mac/1.0"
---

# Conditional highlighting and rule priority

Compare cells with moving thresholds, prioritize overlapping matches and reuse rule sets.

1. Select cells and open `Format > Cell > Conditional Highlighting > Add a Rule`. Choose **Numbers**, **Text**, **Dates**, **Durations** or **Cell**. Use the last type to test for blank cells.

2. For a variable threshold click **Cell Reference** and select a comparison cell. For text, match a substring. For **Date is after**, enter a date or reference the cutoff cell.

3. Choose a preset or **Custom Style**, set text and fill, then click **Done**. Drag rule names to change priority. Only the first matching rule sets the appearance.

![Value → B2 = 95 → C2 = 90 · Rule 1 → B2 > C2 → First match · Rule 2 → B2 > 70 → Skipped](./assets/diagram.svg)

4. Put a narrow condition above a broader one. For 95, a test above 70 placed first would mask a later test above 90.

5. Select source and target together and use **Show Highlighting Rules > Combine Rules**. Under **Advanced Options**, select cells with matching rules to remove one rule across them.
