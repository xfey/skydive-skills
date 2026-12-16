---
name: unreal-engine-landscape-sculpt
title: "Landscape Edit Layers and sculpt brushes"
description: "Keep large relief, erosion and local corrections independently adjustable."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Landscape Sculpt", "Edit Layers", "Erosion"]
sources:
  - title: "Epic Games · Landscape Sculpt Mode in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/landscape-sculpt-mode-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Landscape Edit Layers in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/landscape-edit-layers-in-unreal-engine?application_version=5.6"
---

# Landscape Edit Layers and sculpt brushes

**Landscape Mode → Sculpt → Edit Layers · ⇧2 (Shift+2)**

Keep large relief, erosion and local corrections independently adjustable.

- On a layered Landscape add and name a layer. Select its row before brushing. Lock protects existing work and the eye isolates contributions.

- **Sculpt** raises terrain with LMB and lowers with Shift+LMB. Brush Size sets footprint, Falloff softens edges and Tool Strength controls rate.

- **Smooth** averages nearby heights. **Flatten** samples a target height at stroke start or uses Flatten Target for a fixed elevation.

![Layers / Isolate · Sculpt / Raise + lower · Smooth / Average](./assets/controls.svg)

- Use **Erosion** for slope-driven material redistribution. **Hydro Erosion** models rainfall and sediment flow. Increase iterations for stronger accumulated change.

- Adjust the layer's sculpt **Alpha** to scale its contribution. Collapsing layers combines their results and removes independent control.
