---
name: sketchup-intersect-faces
title: "Intersect Faces and edit scope"
description: "Choose the cutting set and control which group receives intersection edges."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Intersect Faces", "With Model", "With Context", "With Selection"]
sources:
  - title: "SketchUp · Entity Context Menus"
    url: "https://help.sketchup.com/en/context-menu-items-entities"
  - title: "SketchUp · Modeling Complex 3D Shapes with the Solid Tools"
    url: "https://help.sketchup.com/en/sketchup/modeling-complex-3d-shapes-solid-tools"
  - title: "SketchUp · Dividing, Splitting, and Exploding Lines and Faces"
    url: "https://help.sketchup.com/en/sketchup/dividing-splitting-and-exploding-lines-and-faces"
---

# Intersect Faces and edit scope

Select faces, then right-click → **Intersect Faces**. Open the group that should receive the new edges first. Selecting a closed group from outside can leave edges outside its definition.

- **With Model** tests the selection against overlapping geometry throughout the model. A separate group can supply the cutting surface without merging into the target.

- **With Context** confines candidates to the current editing context. Use this inside a group to exclude surrounding geometry outside that group.

![With Model  ·  crossing solid · Cut edges in active group](./assets/controls.svg)

- **With Selection** (also labeled **With Selected**) uses only selected geometry. Include both sets of faces before invoking it. Other overlapping faces do not contribute cuts.

- The resulting edges divide faces where loops close. Hide the cutter, select the bounded patch and delete the unwanted portion. Open surfaces can participate without a volume.

- If selecting one side still highlights both, inspect small gaps or edges outside the face’s context. Re-enter the receiving group and run the intersection on its faces.
