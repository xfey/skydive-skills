---
name: power-bi-relationship-direction
title: "Star schema, cardinality and filter direction"
description: "Choose unique keys and control how filters propagate from dimensions to facts."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Star schema", "Relationships", "Cardinality", "Cross-filter direction"]
sources:
  - title: "Create and manage relationships in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-create-and-manage-relationships"
  - title: "Understand star schema and the importance for Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/guidance/star-schema"
  - title: "Work with Modeling view in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-modeling-view"
---

# Star schema, cardinality and filter direction

Define the fact grain first. Each dimension key identifies one member, while many fact rows may refer to that key.

1. In **Model view** drag the dimension key onto the fact foreign key. Double-click the line to inspect **Cardinality** and **Cross-filter direction**.

2. Use `1:*` with **Single** from dimension to fact. With reversed table order the same relationship reads `*:1`. Match data types and remove duplicate dimension keys.

![Single direction from each dimension](./assets/controls.svg)

3. A `1:1` relationship needs unique values on both sides and filters both ways. A `*:*` relationship permits repeats on both sides and uses limited relationship semantics.

4. For two facts with shared keys, relate a distinct dimension to each. A slicer on that dimension can then filter both without a fact-to-fact join.

5. **Both** allows fact filters back into the dimension. Trace alternative active paths before using it, since two routes can make propagation ambiguous.
