---
name: qgis-spatial-joins
title: "Spatial joins, summary rows and spatial indexes"
description: "Control match cardinality, aggregation and unmatched records in Join attributes by location."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["One-to-one", "One-to-many", "Summary", "Create spatial index", "Join attributes by location"]
sources:
  - title: "QGIS 3.44 · Vector general algorithms"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/qgis/vectorgeneral.html#join-attributes-by-location"
---

# Spatial joins, summary rows and spatial indexes

The target supplies output geometry. The predicate and join method determine how many times it appears.

1. In **Processing → Toolbox** run **Create spatial index** on a supported source for repeated spatial lookups. The index narrows candidates by bounds. The predicate still tests geometry.

2. Open **Join attributes by location**. Put the geometry to retain first and choose the comparison layer and predicate. **intersect** includes boundary contacts. Limit copied fields and give them a prefix.

![Three matches for one target](./assets/controls.svg)

3. For directional tests, a polygon can contain a point while the point is within the polygon. Reverse the predicate when exchanging these inputs.

4. Under **Join type** one-to-many repeats the target per match. One-to-one takes the first match or the largest overlap. First match depends on iteration order.

5. Use **Join attributes by location (summary)** to attach counts, sums or means to one target row. Clear the discard option to retain targets with no matches.
