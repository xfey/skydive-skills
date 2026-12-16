---
name: tableau-replace-source
title: "Replace a data source and repair field references"
description: "Redirect worksheets to a replacement connection and map renamed fields without rebuilding the view."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Replace Data Source", "Replace References", "Invalid fields"]
sources:
  - title: "Tableau · Replace Data Sources"
    url: "https://help.tableau.com/current/pro/desktop/en-us/connect_basic_replace.htm"
  - title: "Tableau · Edit Data Sources"
    url: "https://help.tableau.com/current/pro/desktop/en-us/howto_connect.htm"
  - title: "Tableau · Blend Your Data"
    url: "https://help.tableau.com/current/pro/desktop/en-us/multiple_connections.htm"
---

# Replace a data source and repair field references

Replacement redirects field references across sheets. Editing a connection changes the endpoint of an existing source.

1. Choose **Data → New Data Source** to connect the replacement. Return to a worksheet containing at least one field from the old source.

2. Choose **Data → Replace Data Source**. Set **Current** and **Replacement**. Enable **Replace current worksheet only** to restrict the change.

![Current · Replacement · Replace References](./assets/controls.svg)

3. A red exclamation mark in the **Data** pane flags an unresolved field. Right-click it, choose **Replace References** and select the equivalent new field.

4. Match type and grain as well as name. A timestamp mapped to a date loses intraday detail. Inspect dependent calculations and filters before closing the old source.
