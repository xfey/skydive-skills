---
name: unreal-engine-mesh-lods
title: "Static mesh LOD reduction and switch thresholds"
description: "Control how much geometry survives at each projected screen size."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["LOD Group", "Screen Size", "Percent Triangles"]
sources:
  - title: "Epic Games · Static Mesh Automatic LOD Generation in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/static-mesh-automatic-lod-generation-in-unreal-engine?application_version=5.6"
---

# Static mesh LOD reduction and switch thresholds

**Static Mesh Editor → Details → LOD Settings**

Control how much geometry survives at each projected screen size.

- Pick an **LOD Group** preset before manual edits. Changing groups can replace existing reduction settings.

- Set **Number of LODs** including LOD 0 and click Apply Changes. Three levels create indices 0, 1 and 2.

- Expand **LOD 1 → Reduction Settings**. Set Percent Triangles relative to the reduction base LOD. Inspect silhouette and UV seams with the viewport LOD picker.

![LOD 0 / Source · LOD 1 / Reduced · Screen Size / Switch](./assets/controls.svg)

- Clear **Auto Compute LOD Distances** to edit Screen Size. Lower thresholds delay switching to coarser meshes as the object recedes.

- Return the preview to **Auto** and dolly through transitions. Nanite rendering selects clusters continuously, so evaluate discrete LODs on the conventional rendering path.
