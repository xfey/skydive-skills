---
name: unreal-engine-nanite-views
title: "Nanite cluster and overdraw diagnostics"
description: "Read Nanite coverage, adaptive detail and overlapping layers in the viewport."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Nanite Visualization", "Clusters", "Overdraw"]
sources:
  - title: "Epic Games · Nanite Virtualized Geometry in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite-virtualized-geometry-in-unreal-engine?application_version=5.6"
---

# Nanite cluster and overdraw diagnostics

**Level viewport → Lit → Nanite Visualization → Overview**

Read Nanite coverage, adaptive detail and overlapping layers in the viewport.

- **Mask** identifies geometry rendered by Nanite. If an enabled mesh is absent, inspect material blend mode and rendering platform support.

- **Triangles** colors individual rendered triangles. Move closer and watch detail refine with projected size.

- **Clusters** colors groups of triangles selected together. Color boundaries show grouping, with no inherent ranking by cost.

![Clusters / Groups · Triangles / Detail · Overdraw / Depth layers](./assets/controls.svg)

- **Instances** separates repeated placements. Use **Overdraw** to find many visible depth layers such as nearly coincident surfaces.

- Move the camera through dense areas and compare with **Evaluate WPO** where available. Animated materials can change bounds and culling efficiency.
