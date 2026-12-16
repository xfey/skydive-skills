---
name: unreal-engine-modeling-remesh
title: "Remeshing, simplification and UV projection"
description: "Redistribute triangles, reduce a mesh budget and rebuild projected texture coordinates."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Remesh", "Simplify", "Project UVs"]
sources:
  - title: "Epic Games · Modeling Tools in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/modeling-tools-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Modeling Mode in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/modeling-mode-in-unreal-engine?application_version=5.6"
---

# Remeshing, simplification and UV projection

**Modeling Mode → Mesh → Remesh · ⇧5 (Shift+5)**

Redistribute triangles, reduce a mesh budget and rebuild projected texture coordinates.

- Set a target edge length or triangle count in **Remesh**. Shorter edges increase density. Enable wireframe in the preview to inspect distribution.

- Use boundary and seam constraints to limit movement. Reprojection pulls new vertices toward the input surface. Accept before switching tools.

- Choose **Simplify** for reduction. A target of 50% aims at half the input triangles. Constraints can prevent reaching the target.

![Remesh / Even edges · Simplify / Fewer faces · Project UVs / Coordinates](./assets/controls.svg)

- Open **UVs → Project UVs**. Pick the UV channel and a plane for flat surfaces, a cylinder for wraps or a box for multiple sides.

- Adjust the projection gizmo and inspect checker scale at seams. Projection may overlap islands, so unwrap and pack a separate channel for baked lighting.
