---
name: power-bi-date-roles
title: "Active paths, role-playing dates and USERELATIONSHIP"
description: "Use an alternate date key for one measure or expose two independent date slicers."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Role-playing dimensions", "Inactive relationships", "USERELATIONSHIP"]
sources:
  - title: "Active vs inactive relationship guidance | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/guidance/relationships-active-inactive"
  - title: "Create and manage relationships in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-create-and-manage-relationships"
  - title: "USERELATIONSHIP | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/dax/userelationship-function-dax"
---

# Active paths, role-playing dates and USERELATIONSHIP

A solid line propagates filters by default. A dashed line represents an existing inactive relationship.

1. In **Model view** relate `'Date'[Date]` to `Fact[StartDate]`. Leave **Make this relationship active** selected.

2. Create the second link to `Fact[EndDate]` with the active option cleared. Keep both keys at day grain.

![Two roles, one active path](./assets/controls.svg)

3. Define `Ended = CALCULATE(COUNTROWS(Fact), USERELATIONSHIP('Date'[Date], Fact[EndDate]))`. The end path replaces the competing start path for this calculation.

4. For independent start and end filters, create a second date dimension and give each dimension its own active link. Label the role in each field name.

5. Row-level security follows active relationships only. Activating a path inside a measure does not make it a security path.
