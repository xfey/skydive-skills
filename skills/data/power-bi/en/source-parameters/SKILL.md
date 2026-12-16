---
name: power-bi-source-parameters
title: "Source parameters and connection settings"
description: "Switch server or folder targets without rewriting downstream transformations."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Power Query", "Manage Parameters", "Data source settings"]
sources:
  - title: "Using parameters | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-query/power-query-query-parameters"
  - title: "Get data in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-data-sources"
  - title: "Dynamic M query parameters in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-dynamic-m-query-parameters"
---

# Source parameters and connection settings

An ordinary Power Query parameter supplies a value during query evaluation. It does not add a report control.

1. In Power Query Editor open **Home → Manage Parameters → New Parameter**. Name a text parameter `RootPath` and set **Current Value** to the development folder.

2. Choose **List of values** for suggested targets. A default is a suggestion. The current value drives evaluation.

![One path shared by queries](./assets/controls.svg)

3. Replace the path literal in the Source step with `Folder.Files(RootPath)`. Use the same parameter in related queries to avoid partial switches.

4. Set the production value and apply. In Desktop open **File → Options and settings → Data source settings** to inspect the connection and credentials for the new target.

5. For a report selection to alter a supported DirectQuery request, bind a model column under **Properties → Advanced → Bind to parameter**. A normal Import refresh parameter has no such binding.
