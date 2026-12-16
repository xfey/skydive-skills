---
name: gws-tables
title: "Structured tables, column types and references"
description: "Convert an existing range into a typed table and use expanding column references."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sheets", "Tables", "Column types"]
sources:
  - title: "Use tables in Google Sheets"
    url: "https://support.google.com/docs/answer/14239833?hl=en"
---

# Structured tables, column types and references

**Sheets → select range → Format → Convert to table**

- Include one header row. Click the table name above the grid to rename it, for example `Orders`. Give each column a distinct heading.

- Open the column header menu and choose **Edit column type**. Choose a numeric format, date, dropdown, checkbox or smart chip to match the field.

- Invalid types trigger a warning. Choose **None** for mixed data or clear **Show placeholders** to remove input hints.

![Orders[Amount] → 8 + 5 = 13 · Add row → Amount = 7 · SUM → 13 + 7 = 20](./assets/diagram.svg)

- Outside the table enter `=SUM(Orders[Amount])` for the column headed Amount. Adding or removing table rows updates the reference.

- Use the table menu to adjust its range if adjacent pasted rows sit outside the border. Check the last included row before relying on the total.

- **Revert to unformatted data** keeps the values and removes table structure. **Delete table** also removes the data.
