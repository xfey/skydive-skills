---
name: rhino-boolean-solids
title: "Boolean regions, operand order and failure diagnosis"
description: "Read union, difference, intersection and split results by retained volume."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["BooleanUnion", "BooleanIntersection", "BooleanDifference", "BooleanSplit", "Boolean2Objects", "Intersect", "Dir", "Solids", "Boolean operations"]
sources:
  - title: "McNeel · Rhino 8 · BooleanUnion"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/booleanunion.htm"
  - title: "McNeel · Rhino 8 · Intersect"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/intersect.htm"
  - title: "McNeel · Rhino 8 · Dir"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/dir.htm"
---

# Boolean regions, operand order and failure diagnosis

For overlapping closed solids A and B, the **Solid** menu offers four ways to classify the shared volume.

- **Union** (`_BooleanUnion`) keeps both volumes and removes internal faces. **Intersection** (`_BooleanIntersection`) keeps only their common part.

- For **Difference** (`_BooleanDifference`), select A, press Enter, then select cutters B. Reverse that order to get B minus A. **Boolean Split** (`_BooleanSplit`) separates shared and remaining parts.

![Boolean regions, operand order and failure diagnosis · Union / Difference / Intersection](./assets/controls.svg)

- With exactly two objects use **Boolean Two Objects** (`_Boolean2Objects`). Click to cycle through solutions, then press Enter on the desired region.

- If the operation fails, run **Intersection** (`_Intersect`) on the inputs. Look for gaps or branches where a closed loop is expected. For open faces inspect normals with **Direction** (`_Dir`), since orientation controls the retained side.
