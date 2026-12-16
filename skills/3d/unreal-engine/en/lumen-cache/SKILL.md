---
name: unreal-engine-lumen-cache
title: "Diagnose Lumen Scene and Surface Cache gaps"
description: "Identify missing geometry, card coverage gaps and noisy indirect illumination."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Lumen Scene", "Surface Cache", "Final Gather Quality"]
sources:
  - title: "Epic Games · Lumen Technical Details in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-technical-details-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Lumen Global Illumination and Reflections in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine?application_version=5.6"
---

# Diagnose Lumen Scene and Surface Cache gaps

**Viewport → Lit → Lumen → Overview**

Identify missing geometry, card coverage gaps and noisy indirect illumination.

- Compare **Lumen Scene** with Lit. Missing small objects can require higher **Lumen Scene Detail** in a Post Process Volume. View Distance extends coverage.

- Choose **Surface Cache**. Pink areas lack coverage and can appear black in reflections. Use `r.Lumen.Visualize.CardPlacement 1` to see capture cards and 0 to hide.

- Static Mesh Editor → **LOD 0 → Build Settings → Max Lumen Mesh Cards** increases card budget. Split deeply recessed geometry if extra cards fail to reach it.

![Scene / Geometry · Cache / Coverage · Gather / Quality](./assets/controls.svg)

- In the volume raise **Final Gather Quality** for cleaner diffuse GI. **Lumen Scene Lighting Quality** improves scene lighting visible in reflections.

- For leaks in software tracing inspect **Show → Visualize → Mesh Distance Fields**. Thin surfaces may need thickness or higher Distance Field Resolution Scale.
