---
name: unreal-engine-render-scalability
title: "Rendering defaults and scalability groups"
description: "Separate project rendering features from preview quality and runtime resolution."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Engine Scalability Settings", "Screen Percentage", "Rendering Defaults"]
sources:
  - title: "Epic Games · Rendering Settings in the Unreal Engine Project Settings"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/rendering-settings-in-the-unreal-engine-project-settings?application_version=5.6"
  - title: "Epic Games · Scalability Reference for Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/scalability-reference-for-unreal-engine?application_version=5.6"
  - title: "Epic Games · Introduction to Performance Profiling and Configuration in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/introduction-to-performance-profiling-and-configuration-in-unreal-engine?application_version=5.6"
---

# Rendering defaults and scalability groups

**Edit → Project Settings → Engine → Rendering → Default Settings**

Separate project rendering features from preview quality and runtime resolution.

- Set project defaults such as Anti-Aliasing Method, Auto Exposure and Bloom. Some renderer changes request restart and shader recompilation.

- Open **Settings → Engine Scalability Settings** or the 5.6 viewport **Performance and Scalability** menu. Pick an overall preset, then adjust one group.

- Low, Medium, High and Epic correspond to group levels 0–3. Use `sg.ShadowQuality 2` or `sg.EffectsQuality 1` in the console to isolate one contribution.

![Defaults / Features · Groups / Quality · 50% / ¼ pixels](./assets/controls.svg)

- **Screen Percentage** scales each rendering dimension. At 50% only one quarter of native pixels are shaded before upscaling. Editor viewport resolution policies can override runtime values.

- Compare `stat unit` at a fixed view. Editor preview settings are local. Device profiles and Game User Settings determine packaged quality.

- When comparing Lumen quality, check both **Global Illumination** and **Reflections** groups. Lower presets can disable features entirely, changing the rendering path.
