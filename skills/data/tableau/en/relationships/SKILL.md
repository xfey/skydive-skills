---
name: tableau-relationships
title: "Logical relationships and performance options"
description: "Relate tables at independent grains and tune matching assumptions on each end of the relationship."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Relationships", "Cardinality", "Referential Integrity"]
sources:
  - title: "Tableau · Relate Your Data"
    url: "https://help.tableau.com/current/pro/desktop/en-us/relate_tables.htm"
  - title: "Tableau · Optimize Relationships Using Performance Options"
    url: "https://help.tableau.com/current/pro/desktop/en-us/datasource_relationships_perfoptions.htm"
  - title: "Tableau · The Tableau Data Model"
    url: "https://help.tableau.com/current/pro/desktop/en-us/datasource_datamodel.htm"
---

# Logical relationships and performance options

The curved line (noodle) connects logical tables. Tableau chooses joins and aggregation from the fields each view uses.

1. On **Data Source**, drop a second table beside the first. Click the line to edit the field pair and operator. Add pairs for a composite key.

2. Expand **Performance Options**. Set **Cardinality** to **One** only on a side where the complete key is unique. **Many** allows repeats.

![Unique key · Repeated key · Query grain](./assets/controls.svg)

3. For each direction, **All Records Match** asserts every key has a counterpart. A false assertion can discard unmatched rows.

4. Keep **Many** and **Some Records Match** on both ends when uncertain. Double-click a table to inspect the physical joins inside it.
