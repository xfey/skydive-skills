---
name: gws-pivot-tables
title: "Pivot table layout and drill-down"
description: "Place dimensions and measures, display percentages and inspect the rows behind a total."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sheets", "Pivot tables", "Drill-down"]
sources:
  - title: "Create & use pivot tables"
    url: "https://support.google.com/docs/answer/1272900?hl=en"
  - title: "Customize a pivot table"
    url: "https://support.google.com/docs/answer/7572895?hl=en"
---

# Pivot table layout and drill-down

**Sheets → select source with headers → Insert → Pivot table**

- Give every source column a heading. Confirm the range and choose a new sheet or an empty destination in an existing sheet.

- In the editor choose **Rows → Add** for a category and **Columns → Add** for a period. Add a second row field below the first for nesting.

- Under **Values → Add**, select a numeric field. Choose **Summarize by → SUM** for totals or **COUNTA** for populated entries.

![Category / Q1 / Q2 / Total · A / 3 / 7 / 10 · B / 4 / 6 / 10 · Total / 7 / 13 / 20](./assets/diagram.svg)

- Change **Show as** to a percentage of row, column or grand total. The denominator changes with this choice. Add the field twice to retain raw totals.

- Use **Filters → Add** to restrict the source rows. After adding new records check that the data range and any manually checked filter values include them.

- Double-click a value cell to open its contributing source rows in a new sheet. Edit the original source to recalculate the pivot.
