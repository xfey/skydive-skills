---
name: unreal-engine-foliage-placement
title: "Foliage density, placement filters and distance fade"
description: "Distribute instanced meshes by surface and control their visible distance."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Foliage Mode", "Align to Normal", "Cull Distance"]
sources:
  - title: "Epic Games · Foliage Mode in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/foliage-mode-in-unreal-engine?application_version=5.6"
---

# Foliage density, placement filters and distance fade

**Modes → Foliage → Paint · ⇧3 (Shift+3)**

Distribute instanced meshes by surface and control their visible distance.

- Drag static meshes into the palette and tick active types. Static Mesh Foliage batches instances. Actor Foliage places separate actors at higher cost.

- Brush **Point Density** multiplies each type's Density. Radius enforces spacing. Hold Shift while painting to erase toward **Erase Density**.

- Enable Landscape or Static Mesh surface filters. Set **Ground Slope Angle** in degrees and **Height** in world Z. A horizontal surface has slope 0°.

![Density / Spacing · Slope / Orientation · Distance / Fade](./assets/controls.svg)

- Choose Uniform or Free scaling and set min/max. **Align to Normal** tilts instances with the surface. Use **Reapply** with selected properties to revise existing strokes.

- For conventional meshes set Start and End **Cull Distance**. Multiply a material mask by **PerInstanceFadeAmount** to fade from 1 to 0. Nanite foliage ignores these cull and fade settings.
