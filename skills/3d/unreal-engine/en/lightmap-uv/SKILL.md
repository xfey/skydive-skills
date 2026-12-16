---
name: unreal-engine-lightmap-uv
title: "Repack static lightmap UV charts"
description: "Set up a unique, padded UV channel for baked static lighting."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Lightmap UVs", "Build Settings", "Lightmap Coordinate Index"]
sources:
  - title: "Epic Games · Generating Lightmap UVs in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/generating-lightmap-uvs-in-unreal-engine?application_version=5.6"
---

# Repack static lightmap UV charts

**Static Mesh Editor → Details → LOD 0 → Build Settings**

Set up a unique, padded UV channel for baked static lighting.

- Enable **Generate Lightmap UVs**. Set **Source Lightmap Index** to the existing chart layout, commonly UV 0.

- Choose a separate **Destination Lightmap Index**, often 1. Generation repacks existing islands and does not cut new seams.

- Set **Min Lightmap Resolution** to the smallest intended bake resolution, such as 64. This controls padding in texels. Apply Changes.

![UV 0 / Source islands · UV 1 / Padded atlas · 64 → 128 / Bake size](./assets/controls.svg)

- Under **General Settings** match **Light Map Coordinate Index** to the destination. Set the actual Light Map Resolution at or above the packing minimum.

- Select the destination in the toolbar UV preview. Overlapping or folded faces within one chart require seam or unwrap edits before repacking.
