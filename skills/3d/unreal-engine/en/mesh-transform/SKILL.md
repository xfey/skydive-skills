---
name: unreal-engine-mesh-transform
title: "Bake pivots, convert meshes and merge actors"
description: "Choose between changing mesh space, changing representation and combining draw geometry."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Edit Pivot", "Bake Transform", "Convert", "Merge Actors"]
sources:
  - title: "Epic Games · Modeling Tools in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/modeling-tools-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Merging Actors in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/merging-actors-in-unreal-engine?application_version=5.6"
---

# Bake pivots, convert meshes and merge actors

**Modeling Mode → XForm → Edit Pivot · ⇧5 (Shift+5)**

Choose between changing mesh space, changing representation and combining draw geometry.

- Drag the gizmo or choose a bounding-box preset. **Apply to All LODs** keeps lower levels aligned. Accept bakes the pivot into the asset and affects other instances.

- Use **Bake Transform** to transfer rotation or scale into vertices. Inspect normals after negative scaling and the remaining actor transform.

- **Convert** changes output type. Dynamic Mesh lives in the level. Choose Static Mesh and an asset path to reuse it across levels.

![Pivot / Mesh origin · Bake / Vertex space · Batch / Instances](./assets/controls.svg)

- Select multiple actors → **Actor → Merge Actors → Merge Actor Settings**. Merge combines geometry by material. Batch groups identical meshes into instances.

- **Simplify** builds a reduced proxy. **Approximate** handles complex source surfaces. Set the output pivot and inspect replacement options before creating the asset.
