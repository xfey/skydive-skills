---
name: tableau-physical-joins
title: "Physical joins and row multiplication"
description: "Choose which unmatched keys survive and predict row counts before aggregating joined fields."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Join clauses", "Inner", "Left", "Right", "Full outer"]
sources:
  - title: "Tableau · Join Your Data"
    url: "https://help.tableau.com/current/pro/desktop/en-us/joining_tables.htm"
  - title: "Tableau · How Relationships Differ From Joins"
    url: "https://help.tableau.com/current/pro/desktop/en-us/datasource_relationships_learnmorepage.htm"
---

# Physical joins and row multiplication

Physical tables inside one logical table produce a fixed row set before worksheet aggregation.

1. Double-click a logical table on **Data Source**. Drop the next table inside it and click the join icon. For another database use **Connections → Add** first.

2. Pair compatible fields and choose an operator. Multiple clauses must all hold. For equality, null keys ordinarily fail to match.

![Inner · Left · Right · Full Outer](./assets/controls.svg)

3. **Inner** keeps matched pairs. **Left** or **Right** additionally retains that side’s unmatched rows. **Full Outer** retains both sides, filling absent fields with nulls.

4. A key appearing twice on the left and three times on the right produces six matches. Use a logical relationship to preserve independent totals.
