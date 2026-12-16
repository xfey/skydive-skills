---
name: tableau-set-actions
title: "Set actions and asymmetric drill-down"
description: "Expand selected parents only and control how repeated selections or clearing change membership."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Change Set Values", "Drill-down", "Selection"]
sources:
  - title: "Tableau · Set Actions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/actions_sets.htm"
  - title: "Tableau · Create Sets"
    url: "https://help.tableau.com/current/pro/desktop/en-us/sortgroup_sets_create.htm"
  - title: "Tableau · Logical Functions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/functions_functions_logical.htm"
---

# Set actions and asymmetric drill-down

A set action writes member keys to a set. A calculation can expose child labels only for those keys.

1. Create an empty set `[Open]` on `[Parent]`. Place the parent on **Rows**, followed by `IF [Open] THEN [Child] ELSE '' END` for text children.

2. Choose **Dashboard → Actions → Add Action → Change Set Values**. Select a source sheet containing the parent and choose the source’s set as the target.

![Select · Change Set Values · Drill-down](./assets/controls.svg)

3. Run on **Select** for deliberate expansion, **Hover** for a preview or **Menu** for a tooltip command. **Assign values to set** replaces membership. **Add** accumulates and **Remove** subtracts.

4. On clearing, keep the set to preserve open branches, remove all values to collapse them, or add all values to expand every parent.
