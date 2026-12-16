---
name: tableau-data-blending
title: "Data blending and active linking fields"
description: "Combine separate aggregate results on a worksheet and diagnose missing or ambiguous secondary values."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Primary", "Secondary", "Blend relationships"]
sources:
  - title: "Tableau · Blend Your Data"
    url: "https://help.tableau.com/current/pro/desktop/en-us/multiple_connections.htm"
  - title: "Tableau · Troubleshoot Data Blending"
    url: "https://help.tableau.com/current/pro/desktop/en-us/multipleconnections_troubleshooting.htm"
---

# Data blending and active linking fields

The first source used on each sheet supplies its member domain. The secondary source contributes aggregated matches.

1. Connect separately with **Data → New Data Source**. Place the primary key on **Rows**. Look for a blue check on the primary and orange on a used secondary.

2. For differently named keys open **Data → Edit Blend Relationships → Custom → Add**. Pair fields of the same type.

![Primary · Active link · Secondary](./assets/controls.svg)

3. In the secondary **Data** pane toggle the link icon beside each key. An additional active link narrows the match to a finer combination.

4. Drag in the secondary measure. Null can mean no match. An asterisk for `ATTR()` means several distinct values at this grain. Add a finer link or aggregate explicitly.
