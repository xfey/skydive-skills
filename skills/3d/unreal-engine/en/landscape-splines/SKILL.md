---
name: unreal-engine-landscape-splines
title: "Landscape splines and continuous road meshes"
description: "Fit terrain and repeated mesh segments to editable spline control points."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Landscape Splines", "Reserve for Splines", "Spline Meshes"]
sources:
  - title: "Epic Games · Landscape Splines in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/landscape-splines-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Landscape Edit Layers in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/landscape-edit-layers-in-unreal-engine?application_version=5.6"
---

# Landscape splines and continuous road meshes

**Landscape → Manage → Splines · ⇧2 (Shift+2)**

Fit terrain and repeated mesh segments to editable spline control points.

- On a layered Landscape create an empty edit layer, right-click → **Reserve for Splines**. Reserving a populated layer clears existing edits on it.

- Use **⌘+click (Ctrl+click)** to create a control point and repeat with the same modifier to connect segments. Drag points to change elevation or rotate to redirect tangents.

- Set **Width** for half-width and **Side Falloff** for shoulder transition. Toggle Raise Terrain and Lower Terrain according to the required cut or fill.

![Points / Tangents · Width / Falloff · Segments / Mesh](./assets/controls.svg)

- Select segments → **Spline Meshes → +**. Assign a mesh, match Forward Axis to its length and adjust Scale to Width for continuous coverage.

- Enter a Landscape material **Layer Name** for paint along the spline. The reserved layer updates as points move. Direct Apply Splines on an unlayered terrain writes the deformation.
