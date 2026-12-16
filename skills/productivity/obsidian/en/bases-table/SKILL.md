---
name: obsidian-bases-table
title: "Bases tables, sort priority and grouped summaries"
description: "Set column visibility and row height, arrange multiple sorts and summarize values by group."
app: obsidian
app_name: "Obsidian"
app_version: "1.9+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Bases", "Table", "Group by", "Summarize..."]
sources:
  - title: "Obsidian Help · Views"
    url: "https://help.obsidian.md/bases/views"
  - title: "Obsidian Help · Table view"
    url: "https://help.obsidian.md/bases/views/table"
  - title: "Obsidian Help · Introduction to Bases"
    url: "https://help.obsidian.md/bases"
---

# Bases tables, sort priority and grouped summaries

A table row represents one file. Editing a note property in a cell updates that file, while the view owns the column arrangement.

1. Enable `Settings > Core plugins > Bases`. Select **Table** in the view settings. Use **Properties** to show fields and drag headers to reorder. Adjust **Row height** for multiline values.

2. Use `Sort > Add sort` repeatedly. Drag the handles to set priority. A second key breaks ties in the first. Dates offer **New to old**, numbers **1 → 0**.

![Ordering rows and summarizing groups](./assets/bases-table.svg)

3. In current versions use `Group > Group by` to select a field or right-click its header for **Group by this property**. **Manual** lets you rearrange groups independently of row sorts.

4. Right-click a column and choose **Summarize...**. The total appears at the bottom and group summaries at each group’s top. The results menu offers **Limit number of results** and **Export CSV...**.
