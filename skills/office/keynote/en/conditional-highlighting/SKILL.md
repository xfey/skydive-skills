---
name: keynote-conditional-highlighting
title: "Conditional highlighting, rule priority and cell comparisons"
description: "Compare values with a dynamic threshold and combine rules across table cells."
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Conditional Highlighting", "Cell Reference", "Custom Style", "Combine Rules"]
sources:
  - title: "Highlight cells conditionally in Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/tan7919debab/mac"
  - title: "Calculate values using data in table cells in Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/calculate-values-using-data-in-table-cells-tanfb0588a84/16.0/mac/1.0"
---

# Conditional highlighting, rule priority and cell comparisons

Compare values with a dynamic threshold and combine rules across table cells.

1. Select the cells and choose `Format > Cell > Conditional Highlighting > Add a Rule`. Match the rule type to the stored data, such as numbers or dates.

2. Choose a comparison and enter a threshold. For a changing threshold click **Cell Reference** and select the comparison cell or type its address.

3. Choose a preset or **Custom Style** to set font color, weight and cell fill. Click **Done**.

![Cell Reference — B2 > C2 · First match — Top to bottom · Combine Rules — Selected cells](./assets/diagram.svg)

4. When two conditions match, the first rule wins. Drag a narrower condition such as `>90` above a broader `>70` condition.

5. Select source and target cells together and choose `Cell > Show Highlighting Rules > Combine Rules`. Use **Advanced Options** to clear all rules on the selection.
