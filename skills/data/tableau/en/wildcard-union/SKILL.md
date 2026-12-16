---
name: tableau-wildcard-union
title: "Manual and wildcard unions"
description: "Append rows across matching files or sheets and reconcile columns with different headers."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Union", "Wildcard", "Table Name"]
sources:
  - title: "Tableau · Union Your Data"
    url: "https://help.tableau.com/current/pro/desktop/en-us/union.htm"
  - title: "Tableau · Join Your Data"
    url: "https://help.tableau.com/current/pro/desktop/en-us/joining_tables.htm"
---

# Manual and wildcard unions

A union stacks records in one connection. Matching column names determine where values land.

1. On **Data Source**, double-click **New Union**. Drag tables into the dialog for a fixed list, then choose **Apply**.

2. For supported file connections choose **Wildcard (automatic)**. In **Include** enter `part_*`. Expand the search to subfolders only if those files share the structure.

![Matched tables · Stack rows · Merge fields](./assets/controls.svg)

3. Use generated **Table Name** or **Sheet** to trace each row. A refresh can pick up new matches. Use **Edit Union** to change the pattern.

4. Different headers create separate columns with null gaps. Select equivalent columns in the grid and choose **Merge mismatched fields** from their menu.
