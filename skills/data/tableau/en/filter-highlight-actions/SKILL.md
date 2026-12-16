---
name: tableau-filter-highlight-actions
title: "Dashboard filter and highlight actions"
description: "Map selected source keys to targets, choose a trigger and determine what remains on clearing."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Filter action", "Highlight action", "Selected Fields"]
sources:
  - title: "Tableau · Filter Actions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/actions_filter.htm"
  - title: "Tableau · Create Advanced Highlight Actions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/actions_highlight_advanced.htm"
  - title: "Tableau · Actions and Dashboards"
    url: "https://help.tableau.com/current/pro/desktop/en-us/actions_dashboards.htm"
---

# Dashboard filter and highlight actions

Filtering changes target membership. Highlighting keeps the other marks visible in subdued colors.

1. Use a sheet’s **Use as Filter** shortcut or **Dashboard → Actions → Add Action → Filter**. Select source and target sheets. Edit the generated action to narrow its targets.

2. Choose **Hover** for preview, **Select** for clicks or **Menu** for a tooltip command. Enable **Single-select only** to ignore multi-mark selections where available.

![Trigger · Filter target · Clear](./assets/controls.svg)

3. Under **Selected Fields** pair the source key and target key explicitly. **All Fields** may pass extra dimensions. On clearing choose **Leave the filter**, **Show all values** or **Exclude all values**.

4. For emphasis choose **Add Action → Highlight** and match on selected fields. Clearing the highlight restores the other marks without rebuilding a filtered subset.
