---
name: power-bi-storage-modes
title: "Import, DirectQuery and Dual in composite models"
description: "Route a table through memory or its source according to the query and relationships."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Get data", "Import", "DirectQuery", "Dual", "Composite models"]
sources:
  - title: "Table storage mode in Power BI semantic models | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-storage-mode"
  - title: "Use composite models in Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-composite-models"
  - title: "Get data in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-data-sources"
---

# Import, DirectQuery and Dual in composite models

Storage mode belongs to a table. A composite model can mix modes or connect to multiple DirectQuery sources.

1. Open **Home → Get data**, choose a supporting connector such as SQL Server and enter the server. Choose **Import** or **DirectQuery** before selecting tables.

2. Import holds a snapshot until refresh. DirectQuery translates visual requests into source queries, subject to caching and source latency.

![Same source · dimension query paths](./assets/controls.svg)

3. In **Model view**, select a table and expand **Properties → Advanced → Storage mode**. Moving to Import can be irreversible in Desktop.

4. For a shared dimension, **Dual** can serve a slicer from cache and join a same-source DirectQuery fact at the source. Refresh the cache to keep keys aligned.

5. Across source groups relationships are limited. Unmatched keys can disappear from grouped results, so compare distinct keys on both sides.
