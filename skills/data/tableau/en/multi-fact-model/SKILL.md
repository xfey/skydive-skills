---
name: tableau-multi-fact-model
title: "Multiple base tables and shared dimensions"
description: "Connect independent fact tables through a shared table and align measures on its dimensions."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Multi-fact", "Base tables", "Stitching"]
sources:
  - title: "Tableau · Build a Multi-Fact Relationship Data Model"
    url: "https://help.tableau.com/current/pro/desktop/en-us/datasource_mfr_build.htm"
  - title: "Tableau · About Multi-fact Relationship Data Models"
    url: "https://help.tableau.com/current/pro/desktop/en-us/datasource_mfr_multiple_base_tables.htm"
---

# Multiple base tables and shared dimensions

Each base table starts its own tree. A shared dimension gives measures from different trees a common grouping.

1. On **Data Source**, place the first fact table. Drag the other fact to **New Base Table** at the left of the canvas.

2. Drag a dimension table beside the first base. Drag from the second base to that same table to add an incoming relationship.

![Base tables · Shared table · View](./assets/controls.svg)

3. Click each line separately to pair the local key with its shared key. Two copies of a dimension table would form separate branches.

4. Put the shared dimension on **Rows** and add a measure from each base. A dimension unique to one branch can repeat the unrelated measure across members.
