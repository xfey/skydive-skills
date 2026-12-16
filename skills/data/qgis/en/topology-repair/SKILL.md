---
name: qgis-topology-repair
title: "Topology Checker rules and geometry repair"
description: "Distinguish gaps between features from invalid rings and choose a repair method."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Topology Checker", "Check validity", "Fix geometries", "Overlap", "Gaps"]
sources:
  - title: "QGIS 3.44 · Topology Checker"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/plugins/core_plugins/plugins_topology_checker.html"
  - title: "QGIS 3.44 · Vector geometry"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/qgis/vectorgeometry.html#fix-geometries"
---

# Topology Checker rules and geometry repair

Two valid polygons can still overlap. Neighbor relationships and single-feature validity need separate tests.

1. In **Plugins → Manage and Install Plugins** enable **Topology Checker**. Open its panel from **Vector**, configure a polygon layer and add **must not overlap** or **must not have gaps**.

2. Validate the layer and double-click an error to zoom. Edit shared edges with snapping and topological editing. Check whether a reported gap is an intentional hole.

![Different error classes](./assets/controls.svg)

3. In **Processing → Toolbox** run **Check validity** for individual geometry defects. Inspect the error points for self-intersections and use **Fix geometries** on the affected layer.

4. **Linework** nodes ring edges and rebuilds polygons. **Structure** interprets shells and holes and assumes correct ring roles. The output can be multipart. Run the neighbor rules again on the result.
