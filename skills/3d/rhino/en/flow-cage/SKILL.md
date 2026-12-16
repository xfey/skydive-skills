---
name: rhino-flow-cage
title: "FlowAlongSrf mapping and CageEdit falloff"
description: "Map geometry by surface coordinates or distribute deformation through a control cage."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["FlowAlongSrf", "Dir", "CageEdit", "UDT", "UV", "Deformation"]
sources:
  - title: "McNeel · Rhino 8 · FlowAlongSrf"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/flowalongsrf.htm"
  - title: "McNeel · Rhino 8 · CageEdit"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/cageedit.htm"
  - title: "McNeel · Rhino 8 · Dir"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/dir.htm"
---

# FlowAlongSrf mapping and CageEdit falloff

Rhino’s Universal Deformation Technology (UDT) includes surface flow and cage deformation. Choose the reference that determines the movement.

- In **Transform → Flow along Surface** (`_FlowAlongSrf`), select geometry, base surface and target. With **AutoAdjust** on, pick near matching corners and corresponding edges to define origin and U.

- With it off, check actual UV and normal directions using **Direction** (`_Dir`). Uneven parameter spacing on the target stretches the mapping. **Rigid** moves objects as units.

![FlowAlongSrf mapping and CageEdit falloff · Base · UV / Target · UV / CageEdit](./assets/controls.svg)

- For **CageEdit** (`_CageEdit`), select captive objects then **BoundingBox**. Set point counts and degrees per axis. Increasing counts permits more local edits. Move cage points to deform all captives together.

- **Global** affects the full selection. **Local** uses **Falloff distance** around the controller. **PreserveStructure** limits extra control points on curves and surfaces at the expense of fit.
