---
name: numbers-filter-rules
title: "All, any and reusable filter rules"
description: "Combine text, number and date tests and suspend the full filter set without deleting it."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Add a Filter", "Add a Rule", "All", "Any"]
sources:
  - title: "Filter data in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/filter-data-tan28bd63a8a/mac"
  - title: "Alphabetize or sort table data in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/alphabetize-or-sort-data-in-a-table-tanb46cee2b1/mac"
  - title: "Keyboard shortcuts for Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/keyboard-shortcuts-tana45192591/mac"
---

# All, any and reusable filter rules

Combine text, number and date tests and suspend the full filter set without deleting it.

1. Click the table, open `Organize > Filter` and click **Add a Filter**. Choose a column, a data type and a condition, then enter its comparison value.

2. Choose a text rule such as **begins with** for prefixes. Use numeric limits for quantities and date rules for calendar cutoffs.

3. Use **Add a Rule** for another test on the same column or **Add a Filter** for another column. A new rule takes effect as it is completed.

![Matches → A · B → B · C · All → B → Intersection · Any → A · B · C → Union](./assets/diagram.svg)

4. Choose **Match All Filters** or **Match Any Filters** from the top pop-up menu. Two bounds on one interval need all conditions. Alternative prefixes need any match.

5. Deselect **Filters** to show the full table while retaining the rules. Press ⌥⌘F to toggle the filter set. Delete an individual rule only to remove that test permanently.
