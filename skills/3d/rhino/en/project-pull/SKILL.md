---
name: rhino-project-pull
title: "Project directions and Pull to surface normals"
description: "Place curves on a target using parallel rays or local closest points."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Project", "Pull", "CPlaneZ", "Surface normal"]
sources:
  - title: "McNeel · Rhino 8 · Project"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/project.htm"
  - title: "McNeel · Rhino 8 · Pull"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/pull.htm"
---

# Project directions and Pull to surface normals

Both commands live under **Curve → Curve From Objects**. Select the curves or points first, then the receiving geometry.

- **Project** (`_Project`) uses one direction. **Direction → CPlaneZ** follows the active construction plane normal. **View** follows the view direction and **Custom** takes a direction you define.

- A ray can miss the target or hit several faces. For a partial or doubled result inspect a side view along the profile and restrict the target selection.

![Project directions and Pull to surface normals · Project · CPlane Z / Pull](./assets/controls.svg)

- **Pullback** (`_Pull`) seeks nearby points along the target normals. Place the source close to the intended side, particularly around folds where the nearest face changes.

- With **Loose**, Rhino maps edit points. Between those points the curve can lift off the target. Clear it for a trimming curve.
