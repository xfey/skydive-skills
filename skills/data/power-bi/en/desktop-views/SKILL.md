---
name: power-bi-desktop-views
title: "Desktop views and model boundaries"
description: "Choose a workspace for inspecting loaded rows, editing metadata or testing a query."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Report view", "Table view", "Model view", "DAX", "TMDL"]
sources:
  - title: "What is Power BI? | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-what-is-desktop"
  - title: "Work with Table view in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-data-view"
  - title: "Work with Modeling view in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-modeling-view"
  - title: "Work with DAX query view | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/dax-query-view"
  - title: "Work with TMDL view | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-tmdl-view"
  - title: "Query overview in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-query-overview"
---

# Desktop views and model boundaries

The left rail switches work surfaces within one file. Power Query opens in a separate editor.

1. **Report view** binds fields to visuals. Selecting a point changes the report context without editing source rows.

2. **Table view** shows loaded data. Sort or filter column headers to inspect values. The icon disappears in a DirectQuery-only model.

![From source to canvas](./assets/controls.svg)

3. **Model view** exposes relationship lines and object properties. Drag a key between cards to define a relationship.

4. **DAX query view** returns tables from `EVALUATE`. **TMDL view** scripts definitions and can apply metadata changes.

5. For changes before load, open **Home → Transform data**. **Close & Apply** sends the query output to the model.
