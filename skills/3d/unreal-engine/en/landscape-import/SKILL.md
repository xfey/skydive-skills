---
name: unreal-engine-landscape-import
title: "Heightmap dimensions and Landscape Z scale"
description: "Match terrain samples to component boundaries and physical elevation range."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Landscape", "Heightmap", "Section Size", "Z Scale"]
sources:
  - title: "Epic Games · Importing and Exporting Landscape Heightmaps in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/importing-and-exporting-landscape-heightmaps-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Creating Landscapes in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/creating-landscapes-in-unreal-engine?application_version=5.6"
---

# Heightmap dimensions and Landscape Z scale

**Modes → Landscape → Manage → New Landscape → Import from File · ⇧2 (Shift+2)**

Match terrain samples to component boundaries and physical elevation range.

- Select a 16-bit grayscale PNG or R16 heightmap. Verify detected dimensions. For tiled sources confirm the tiled import prompt.

- Per axis use vertices = components × sections per component axis × quads per section + 1. Shared edges count once.

- With 8 components, 2 sections per axis and 63 quads per section the axis has 1009 samples. XY Scale 100 gives one metre between vertices.

![1009 / Samples · 8 × 2 × 63 / Quads · Z 200 / 1024 m](./assets/controls.svg)

- For a full-range heightmap use **Z Scale ≈ elevation span in metres × 100 ÷ 512**. A 1024 m span needs 200. Offset Location Z to place the midpoint.

- Check the preview perimeter and **Flip Y Axis** for tile seams, enable Edit Layers where offered, then Import.
