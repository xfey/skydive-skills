---
name: numbers-multi-column-sort
title: "Multi-column sorting and selected rows"
description: "Set sort scope and resolve ties using rules in priority order."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Sort Entire Table", "Sort Selected Rows", "Sort Now"]
sources:
  - title: "Alphabetize or sort table data in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/alphabetize-or-sort-data-in-a-table-tanb46cee2b1/mac"
  - title: "Merge or unmerge cells in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/merge-or-unmerge-cells-tan834b645e7/mac"
  - title: "Keyboard shortcuts for Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/keyboard-shortcuts-tana45192591/mac"
---

# Multi-column sorting and selected rows

Set sort scope and resolve ties using rules in priority order.

1. Select a table or the intended row range and open `Organize > Sort`. Choose **Sort Entire Table** or **Sort Selected Rows** before adding rules.

2. Click **Add a Column**, select the primary key and choose **Ascending** or **Descending**. Records move together across the table.

3. Add a second column to order ties within the first. Drag a rule’s reorder handle to change priority, then click **Sort Now**. Press ⇧⌘R to reapply the rules.

![Input → B2 · A1 → A3 · B1 · Key 1 → A → B → A1 A3 · B2 B1 · Key 2 → 3 → 1 → A3 A1 · B2 B1](./assets/diagram.svg)

4. A column letter’s **Sort Ascending** command is a quick single-key sort. Hidden data participates. Headers and footers retain their positions.

5. Categorized tables sort within groups. For a blocked sort, unmerge cells spanning adjacent rows using `Table > Unmerge Cells` before retrying.
