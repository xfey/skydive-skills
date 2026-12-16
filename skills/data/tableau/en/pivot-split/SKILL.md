---
name: tableau-pivot-split
title: "Pivot columns to rows and split strings"
description: "Reshape repeated columns into name/value pairs or separate delimited values into new fields."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Pivot", "Split", "Custom Split"]
sources:
  - title: "Tableau · Pivot Data from Columns to Rows"
    url: "https://help.tableau.com/current/pro/desktop/en-us/pivot.htm"
  - title: "Tableau · Split a Field into Multiple Fields"
    url: "https://help.tableau.com/current/pro/desktop/en-us/split.htm"
---

# Pivot columns to rows and split strings

Pivot increases row count. Split adds fields while preserving the original string and row count.

1. In a supported file’s **Data Source** grid select at least two columns and choose **Pivot** from a header menu. Other fields repeat for each selected column.

2. Rename **Pivot field names** and **Pivot field values**. Use **Add Data to Pivot** on another column to extend the pivot. References to replaced columns need remapping.

![Columns · Pivot · Custom Split](./assets/controls.svg)

3. On a string column choose **Split** for inferred delimiters. **Custom Split** accepts a delimiter, a direction from the start or end, and a field count.

4. From the **Data** pane use **Transform → Custom Split**. Where supported, `SPLIT([Key], '-', -1)` returns the last token.
