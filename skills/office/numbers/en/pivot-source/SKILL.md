---
name: numbers-pivot-source
title: "Pivot source ranges and sheet placement"
description: "Choose the full source or selected cells and place the result on a new or existing sheet."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Create Pivot Table", "Source Range", "On Current Sheet"]
sources:
  - title: "Create a pivot table in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/create-a-pivot-table-tan7f62056cf/mac"
  - title: "Add and arrange pivot table data in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/add-and-arrange-pivot-table-data-tanab792c2e4/16.0/mac/1.0"
  - title: "Refresh a pivot table in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/refresh-a-pivot-table-tanaac8c7972/mac"
---

# Pivot source ranges and sheet placement

Choose the full source or selected cells and place the result on a new or existing sheet.

1. Select the source table or a rectangular range and choose `Organize > Create Pivot Table` in the menu bar. Include at least one populated body cell and avoid merged cells spanning adjacent rows.

2. Choose **On New Sheet** to give the pivot room to expand or **On Current Sheet** to keep it beside the source. These choices use the entire table.

3. For a bounded input choose **For Selected Cells on New Sheet** or **For Selected Cells on Current Sheet**. Include the field headings. The source range can be revised later.

![Input → Table → A1:D80 · Scope → Selection → A1:C40 · Location → Current · New → Pivot table](./assets/diagram.svg)

4. The toolbar **Pivot Table** button is the shortcut for a whole table on a new sheet. An empty pivot initially has no assigned fields.

5. Open `Organize > Pivot Options`, drag a label to **Rows** and a measure to **Values**. After source edits use **Refresh** to recalculate the pivot.
