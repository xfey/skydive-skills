---
name: cinema-4d-axis-center
title: "Axis mode, modeling pivots and Axis Center"
description: "Choose whether to move the object origin, reposition geometry around it or temporarily change the modeling pivot."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Axis Center", "Model", "Axis to", "Object to"]
sources:
  - title: "Cinema 4D 2026 · Enable Axis"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/5493.html"
  - title: "Cinema 4D 2026 · Axis Center"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/11100.html"
---

# Axis mode, modeling pivots and Axis Center

Choose whether to move the object origin, reposition geometry around it or temporarily change the modeling pivot.

- In Model or Object mode press **L** for **Enable Axis**. Use **E** to move or **R** to rotate the axis on an editable mesh. Press **L** again before transforming the object.

- In point, edge or polygon mode **L** edits the modeling axis for the selection. Changing the selection can recalculate that pivot.

![Model (Center) · Axis to (Geometry stays) · Object to (Axis stays)](./assets/controls.svg)

- For numeric placement use **⇧C → Axis Center → Center**. Choose **Axis to** to leave vertices fixed in world space or **Object to** to shift the mesh around its axis.

- Disable **Points Center** for bounding-box percentages. With X and Z at 0%, Y at −100% places the pivot at the bottom center in the chosen frame. Include children to measure a whole branch.
