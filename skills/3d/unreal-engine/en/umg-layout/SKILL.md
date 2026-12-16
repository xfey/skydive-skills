---
name: unreal-engine-umg-layout
title: "UMG flow panels, grids and size constraints"
description: "Allocate available space through parent slots and single-child wrappers."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Horizontal Box", "Vertical Box", "Overlay", "Grid Panel", "Size Box", "Scale Box"]
sources:
  - title: "Epic Games · UMG UI Designer Quick Start Guide in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/umg-ui-designer-quick-start-guide-in-unreal-engine?application_version=5.5"
  - title: "Epic Games · Widget Blueprints in UMG for Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/widget-blueprints-in-umg-for-unreal-engine?application_version=5.6"
---

# UMG flow panels, grids and size constraints

**Widget Blueprint → Designer → Palette → Panel**

Allocate available space through parent slots and single-child wrappers.

- Drag a **Horizontal Box** or **Vertical Box** into Hierarchy. Auto uses desired size along the flow axis. Fill distributes remaining space by weight.

- Two Fill slots weighted 1 and 2 receive one third and two thirds of free space. Slot Padding reserves space before alignment.

- **Overlay** stacks children in hierarchy order. **Grid Panel** places children by Row and Column, with spans for multiple cells. Uniform Grid uses equal cells.

![Box / Flow · Grid / Cells · Size Box / Constraints](./assets/controls.svg)

- Right-click a child → **Wrap With → Size Box**. Width and Height Override request a desired size. A tighter parent can still constrain it.

- Wrap content in a **Scale Box**. Scale To Fit preserves aspect inside the allotted area. Scale To Fill may overflow one axis, so set parent Clipping as needed.
