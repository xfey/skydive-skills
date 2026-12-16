---
name: power-bi-tmdl-scripts
title: "TMDL view for bulk metadata edits"
description: "Script selected objects, compare the model diff and apply formatting changes."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["TMDL view", "createOrReplace", "Metadata", "formatString"]
sources:
  - title: "Work with TMDL view | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-tmdl-view"
  - title: "Power BI Desktop projects | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview"
---

# TMDL view for bulk metadata edits

TMDL describes model objects. A script tab is a snapshot of definitions at the time of scripting.

1. Open **TMDL view** and drag measures from **Data** to the editor. Dragging a whole table includes its child objects.

2. Keep the generated `createOrReplace` scope and indentation. Omitting children from a replacement table definition can remove them.

![Bulk format change](./assets/controls.svg)

3. Use `Ctrl+F` to locate `formatString: 0%` and replace only intended matches with `formatString: 0.0%`. Keep DAX expressions intact.

4. Choose **Preview** to compare against the current model. Resolve syntax errors in **Output** and update the preview after further edits.

5. **Apply** changes the open model. Save the file to persist it. If a partition query changed, refresh its data separately.
