---
name: unreal-engine-modeling-polygroups
title: "PolyGroup editing and mesh Booleans"
description: "Edit face regions and combine intersecting mesh volumes directly in the level."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Modeling Mode", "PolyGroup Edit", "Boolean"]
sources:
  - title: "Epic Games · Modeling Mode in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/modeling-mode-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Modeling Tools in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/modeling-tools-in-unreal-engine?application_version=5.6"
---

# PolyGroup editing and mesh Booleans

**Mode dropdown → Modeling → Model → PolyGroup Edit · ⇧5 (Shift+5)**

Edit face regions and combine intersecting mesh volumes directly in the level.

- Enable **Modeling Tools Editor Mode** in Edit → Plugins if missing. Duplicate the mesh asset before editing a single copy of shared geometry.

- Use **Generate PolyGroups** to partition triangles by angle where needed. PolyGroup Edit treats each colored region as a selectable face.

- Select a region → **Extrude** to add side faces. Select group edges → **Bevel** and adjust distance and subdivisions before accepting.

![Groups / Select faces · Extrude / Side walls · A − B / Difference](./assets/controls.svg)

- Select two closed meshes → **Model → Boolean**. Union combines volumes, Intersection retains shared volume and Difference subtracts one operand from the other.

- Check A/B order and output destination in the preview. **Accept** writes the result and applies the chosen input handling. **Cancel** discards the preview.
