---
name: power-bi-types-locale
title: "Column types and locale-aware conversion"
description: "Parse dates and decimals using the source convention while preserving text identifiers."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Power Query", "Data types", "Using Locale"]
sources:
  - title: "Data types in Power Query | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-query/data-types"
  - title: "Query overview in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-query-overview"
---

# Column types and locale-aware conversion

A type conversion interprets the original value. Model formatting only changes its appearance.

1. In **Home → Transform data**, inspect the type icon on each header and the automatic **Changed Type** step.

2. If detection dropped leading zeros, edit or remove the first conversion. Set the identifier to **Text** while its original characters still exist.

![Same text, different dates](./assets/controls.svg)

3. Right-click the source column → **Change Type → Using Locale**. Pair **Date** with English (United Kingdom) for day/month/year strings.

4. For comma decimals, select **Decimal Number** and the source locale. **Fixed Decimal Number** stores four decimal places.

5. Extract day and month from the parsed date with **Add Column → Date**. Ambiguous dates can convert successfully with the two components reversed.
