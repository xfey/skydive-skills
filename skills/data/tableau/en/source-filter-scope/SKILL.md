---
name: tableau-source-filter-scope
title: "Data source filters across related tables"
description: "Choose a per-table or pervasive restriction before worksheet filters run."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Data source filter", "Scope", "Logical table"]
sources:
  - title: "Tableau · Filter Data from Data Sources"
    url: "https://help.tableau.com/current/pro/desktop/en-us/filtering_datasource.htm"
  - title: "Tableau · Relate Your Data"
    url: "https://help.tableau.com/current/pro/desktop/en-us/relate_tables.htm"
  - title: "Tableau · Extract Your Data"
    url: "https://help.tableau.com/current/pro/desktop/en-us/extracting_data.htm"
---

# Data source filters across related tables

A data source filter affects sheets using the source. Its scope also determines how far restrictions propagate in the model.

1. On **Data Source** choose **Filters → Add**. From a sheet right-click the source in **Data** and choose **Edit Data Source Filters**.

2. Choose **Add**, expand the logical table and select a field. Specify allowed values or a range, then set **Scope**.

![Logical model · Per table · Related tables](./assets/controls.svg)

3. Choose the table name alone to restrict input to that logical table. Choose the table and all related tables to propagate matching restrictions through relationships.

4. Calculations referencing multiple tables require the broader scope. For a limit on rows stored in a local file use **Extract → Edit → Filters** when supported.
