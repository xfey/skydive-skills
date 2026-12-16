---
name: power-bi-model-calculations
title: "Measures, calculated columns and calculated tables"
description: "Choose an evaluation context and decide which results to store in an Import model."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["DAX", "Measures", "Calculated columns", "Calculated tables", "Row context"]
sources:
  - title: "Use calculation options in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-calculations-options"
  - title: "Create calculated columns in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-calculated-columns"
  - title: "Create calculated tables in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-calculated-tables"
  - title: "Learn DAX basics in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-quickstart-learn-dax-basics"
  - title: "Create and use parameters to visualize variables in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-what-if"
  - title: "Dynamic M query parameters in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-dynamic-m-query-parameters"
---

# Measures, calculated columns and calculated tables

The formula bar accepts DAX for all three objects. Their evaluation time and output shape differ.

1. In **Data**, right-click `Fact` → **New column**. `Net = Fact[Gross] - Fact[Offset]` uses row context and stores one value per imported row.

2. Use that column to group, sort or filter. A slicer changes which rows participate without recalculating their stored values.

![Import model evaluation](./assets/controls.svg)

3. Choose **Modeling → New measure**. `Total = SUM(Fact[Net])` is evaluated in filter context for each cell, including slicers and related dimensions.

4. **New table** accepts table expressions such as `Keys = DISTINCT(Fact[Key])`. The result can have relationships and is recalculated when dependencies refresh.

5. To avoid storing the intermediate column, use `Total = SUMX(Fact, Fact[Gross] - Fact[Offset])`. The measure iterates the rows visible in each context.
