---
name: unreal-engine-blend-spaces
title: "Blend Space sampling and input smoothing"
description: "Interpolate compatible animation clips over one or two measured inputs."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Blend Space", "Axis Settings", "Smoothing Time"]
sources:
  - title: "Epic Games · Blend Spaces in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/blend-spaces-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Animation Blueprints in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-blueprints-in-unreal-engine?application_version=5.6"
---

# Blend Space sampling and input smoothing

**Content Browser → Add → Animation → Blend Space or Blend Space 1D**

Interpolate compatible animation clips over one or two measured inputs.

- Choose the Skeleton. In **Asset Details → Axis Settings** name each axis and set Min and Max in the same units as the driving variable.

- Use one axis for speed or add direction from −180° to 180°. **Wrap Input** requires compatible animation at both ends to avoid a pop.

- Drag sequences from Asset Browser to sample coordinates. Hold **Shift** to snap. Avoid long thin triangles between unevenly distributed samples.

![Axes / Ranges · Samples / Weights · Smoothing / Response](./assets/controls.svg)

- Move with **⌘ (Ctrl)** held to preview. Add **⌥ (Alt)** to inspect sample influence. Smoothing Time filters input motion, Weight Speed limits individual weight changes.

- Drag the asset into AnimGraph, wire variables to its axis pins and connect the pose output. A value outside the axis clamps unless wrapping is active.
