---
name: unreal-engine-optimization-views
title: "Read optimization view modes"
description: "Distinguish overlapping lights, fragment shader work and inefficient triangle coverage."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Shader Complexity", "Quad Overdraw", "Light Complexity"]
sources:
  - title: "Epic Games · Viewport Modes in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/viewport-modes-in-unreal-engine?application_version=5.6"
---

# Read optimization view modes

**Viewport → Lit → Optimization Viewmodes**

Distinguish overlapping lights, fragment shader work and inefficient triangle coverage.

- Choose **Light Complexity**, ⌥7 (Alt+7), to count non-static lights affecting a surface. Reduce overlapping attenuation radii where the legend runs hot.

- **Shader Complexity**, ⌥8 (Alt+8), estimates pixel cost from instructions and accumulated draws. Transparent layers can push red toward white.

- Texture fetch latency and loop costs vary. Equal instruction counts can produce different GPU times.

![Light overlap / Count · Shader work / Layers · 2 × 2 / Wasted lanes](./assets/controls.svg)

- **Quad Overdraw** highlights partially occupied 2×2 pixel groups. Thin triangles and distant dense meshes can waste lanes even with simple shaders.

- Compare **Shader Complexity & Quads** at a fixed camera distance. Use `ProfileGPU` in Lit mode to measure the affected pass.
