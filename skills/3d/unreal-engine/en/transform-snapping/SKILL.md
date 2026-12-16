---
name: unreal-engine-transform-snapping
title: "Grid increments, surface alignment and floor snapping"
description: "Control translation, rotation and scale increments independently of surface placement."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Grid Snapping", "Surface Snapping", "End"]
sources:
  - title: "Epic Games · Actor Snapping in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/actor-snapping-in-unreal-engine?application_version=5.6"
---

# Grid increments, surface alignment and floor snapping

**Level viewport toolbar → Snapping → grid and surface controls**

Control translation, rotation and scale increments independently of surface placement.

- Use **W / E / R** for Move, Rotate and Scale. Click each grid icon to toggle it and its adjacent value to choose a step.

- A translation step of 100 is one metre in default units. A rotation step of 15° gives six increments per quarter turn.

- **Editor Preferences → Level Editor → Viewports → Snap** holds grid arrays, power-of-two sizes and the legacy percentage scale option. Standard scale steps are additive.

![100 cm / Move · 15° × 6 / Rotate · Normal / Surface offset](./assets/controls.svg)

- Enable **Surface Snapping** while dragging. **Rotate to Surface Normal** follows the slope. **Surface Offset** adds clearance from the contact surface.

- Press **End** for a single downward snap. If the actor floats or sinks, inspect the collision shape on the supporting mesh.
