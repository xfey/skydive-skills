---
name: tableau-incremental-refresh
title: "Incremental refresh and the historical window"
description: "Set a high-water mark, replace equal keys or reload a recent period of a Hyper extract."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Hyper", "Incremental refresh", "Subrange"]
sources:
  - title: "Tableau · Refresh Extracts"
    url: "https://help.tableau.com/current/pro/desktop/en-us/extracting_refresh.htm"
  - title: "Tableau · Extract Your Data"
    url: "https://help.tableau.com/current/pro/desktop/en-us/extracting_data.htm"
---

# Incremental refresh and the historical window

A full refresh rebuilds the snapshot. Incremental refresh compares incoming values with the maximum already stored.

1. Edit the extract. Select **All rows**, disable aggregation and enable **Incremental refresh**. Choose a rising ID or insertion timestamp under **Identify new rows using column**.

2. Without a date window use **Advanced Settings**. Strictly greater values append. Including equals replaces the last boundary rows before reloading that key.

![Append · Replace boundary · Reload interval](./assets/controls.svg)

3. For date keys set **Minimum date range to refresh**, for example 14 days, to capture recent corrections as well as new rows. Older changes need a wider interval or full refresh.

4. Use **Data → [source] → Extract → Refresh**. Inspect **History** for the refresh type and rows added. Rebuild fully after a schema change.
