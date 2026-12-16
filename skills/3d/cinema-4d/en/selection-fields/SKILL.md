---
name: cinema-4d-selection-fields
title: "Selection tags and field thresholds"
description: "Convert a continuous field into binary component membership or retain fractional weights in a vertex map."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Linear Field", "Vertex Map", "Selection"]
sources:
  - title: "Cinema 4D 2026 · Polygon Selection Tag"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TPOLYGONSELECTION.html"
  - title: "Cinema 4D 2026 · Polygon Selection Tag · Fields"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TPOLYGONSELECTION-POLYGONSELECTIONTAG_FIELDGROUP.html"
  - title: "Cinema 4D 2026 · Vertex Map Tag · Fields"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TVERTEXMAP-ID_TAGFIELDGROUP.html"
---

# Selection tags and field thresholds

Convert a continuous field into binary component membership or retain fractional weights in a vertex map.

- Select polygons and run **⇧C → Store Selection**. Name the tag and drag it to a Material tag’s **Selection** field. Deselect an existing selection tag before storing a separate set.

- On the Polygon Selection tag enable **Use Fields** and add a Linear Field. Translate or rotate it to move the boundary without reselecting polygons.

![Linear Field (0 → 1) → Vertex Map (0% … 100%) → Selection (Tolerance 50%)](./assets/controls.svg)

- In **Fields**, a **Tolerance** of 50% accepts values above 0.5. Increasing tolerance admits weaker samples. For a gradual deformer influence use a Vertex Map instead.

- **Use Deformed Points** samples after deformation. Leave it off when this map restricts the same deformer, which needs the weights before evaluation.
