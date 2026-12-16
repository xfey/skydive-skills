---
name: power-bi-project-formats
title: "PBIX files, PBIT templates and PBIP projects"
description: "Choose a working file, a reusable definition or a Git-friendly folder structure."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["PBIX", "PBIT", "PBIP", "Git", "TMDL"]
sources:
  - title: "Power BI Desktop projects | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview"
  - title: "Create and use report templates in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-templates"
  - title: "Work with TMDL view | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-tmdl-view"
---

# PBIX files, PBIT templates and PBIP projects

The extension changes how Desktop stores the report, model and imported data.

1. Save a local model as `.pbix` for a single working file. It includes imported data. A live-connected report still depends on its remote model.

2. Use **File → Export → Power BI template** for `.pbit`. It keeps queries, model and layout without imported rows. Saved filters can still retain literal values.

![Storage for a local Import model](./assets/controls.svg)

3. Opening the template creates a new report. Supply requested parameters and credentials to load data.

4. Use **File → Save as** and select Power BI Project (`.pbip`). The entry file points to `.Report`. A local model has a sibling `.SemanticModel` folder.

5. For Git keep the definitions together and exclude `.pbi/cache.abf` and `.pbi/localSettings.json`. Reopen Desktop after external edits. Convert formats with **Save as**.
