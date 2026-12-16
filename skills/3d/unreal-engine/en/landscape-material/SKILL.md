---
name: unreal-engine-landscape-material
title: "Slope-driven materials and painted Layer Info"
description: "Combine procedural slope masks with normalized or independent paint weights."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["LandscapeLayerBlend", "Layer Info", "WorldAlignedBlend"]
sources:
  - title: "Epic Games · Landscape Materials in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/landscape-materials-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Landscape Paint Mode in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/landscape-paint-mode-in-unreal-engine?application_version=5.6"
---

# Slope-driven materials and painted Layer Info

**Material Graph → LandscapeLayerBlend → Details → Layers → +**

Combine procedural slope masks with normalized or independent paint weights.

- Name entries consistently across color and normal blends. Assign the material under Landscape actor → **Landscape Material**.

- Drive a Lerp with **WorldAlignedBlend** Alpha to separate flat and steep surfaces. Blend Bias shifts the transition and Blend Sharpness narrows it. Feed the result into a base layer.

- **LB Weight Blend** shares a weight budget. **LB Height Blend** uses an extra height input to break up transitions. Keep one reliable base contribution to avoid zero-weight black spots.

![Slope / Automatic · Weight / Shared sum · Alpha / Independent](./assets/controls.svg)

- Landscape → Paint → Target Layers → **+ → Weight-Blended Layer** creates Layer Info for shared weights. Right-click the base → **Fill Layer**.

- For an independent overlay pair **LB Alpha Blend** with **Non Weight-Blended Layer**. Layer Info stores paint semantics while Edit Layers organize non-destructive passes.
