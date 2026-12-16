---
name: unreal-engine-lumen-tracing
title: "Lumen GI, reflections and tracing backends"
description: "Balance distance-field cost against triangle accuracy on supported hardware."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Lumen", "Software Ray Tracing", "Hardware Ray Tracing"]
sources:
  - title: "Epic Games · Lumen Global Illumination and Reflections in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Lumen Technical Details in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-technical-details-in-unreal-engine?application_version=5.6"
---

# Lumen GI, reflections and tracing backends

**Project Settings → Engine → Rendering → Global Illumination and Reflections**

Balance distance-field cost against triangle accuracy on supported hardware.

- Select **Lumen** for Dynamic Global Illumination Method and Reflection Method. Restart for requested rendering changes. Lumen GI disables precomputed lightmap display.

- Software tracing needs **Generate Mesh Distance Fields**. Detail Tracing uses individual mesh fields near the ray origin. Global Tracing uses the merged field.

- On compatible Windows GPUs enable **Support Hardware Ray Tracing** and **Use Hardware Ray Tracing when available**. On supported Apple Silicon, software Lumen is the common path across 5.4–5.6.

![Software / Distance field · Hardware / Triangles · Hit lighting / Shade](./assets/controls.svg)

- For hardware reflections choose **Ray Lighting Mode → Surface Cache** for reuse or **Hit Lighting for Reflections** to shade at the hit point at higher cost.

- In a Post Process Volume override GI and Reflections methods separately. Screen traces run first and can conceal missing off-screen geometry.
