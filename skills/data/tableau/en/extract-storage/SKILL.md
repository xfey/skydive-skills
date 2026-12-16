---
name: tableau-extract-storage
title: "Live queries, extract filters and aggregation"
description: "Control which rows and which level of detail a local Hyper extract retains."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Live", "Extract", "Hyper", "Aggregation"]
sources:
  - title: "Tableau · Extract Your Data"
    url: "https://help.tableau.com/current/pro/desktop/en-us/extracting_data.htm"
  - title: "Tableau · Filter Data from Data Sources"
    url: "https://help.tableau.com/current/pro/desktop/en-us/filtering_datasource.htm"
  - title: "Tableau · Refresh Extracts"
    url: "https://help.tableau.com/current/pro/desktop/en-us/extracting_refresh.htm"
---

# Live queries, extract filters and aggregation

**Live** queries the connection. **Extract** serves views from a snapshot whose contents change on refresh.

1. On **Data Source** select **Extract → Edit**. Under **Data Storage**, use **Logical Tables** for extract filters and aggregation. **Physical Tables** has stricter join requirements and disables these controls.

2. Under **Filters** add criteria to omit rows from the file. An extract filter spans related tables with a single base table. In a multi-fact model it applies per logical table.

![Live · Extract filter · Aggregation](./assets/controls.svg)

3. **Aggregate data for visible dimensions** combines matching rows. **Roll up dates** can further reduce grain. Hide unused identifiers before aggregating to avoid retaining unique rows.

4. Choose **Save Settings**, open a sheet and save the `.hyper` file when prompted. Leave aggregation off for incremental refresh or row-level analysis.
