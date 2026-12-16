---
name: unreal-engine-post-process-volumes
title: "Volume blending, rendering overrides and TSR"
description: "Layer local post effects over global defaults and locate temporal upscaling settings."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Post Process Volume", "Infinite Extent", "TSR"]
sources:
  - title: "Epic Games · Post Process Effects in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/post-process-effects-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Temporal Super Resolution in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/temporal-super-resolution-in-unreal-engine?application_version=5.6"
---

# Volume blending, rendering overrides and TSR

**Place Actors → Volumes → Post Process Volume → Details**

Layer local post effects over global defaults and locate temporal upscaling settings.

- Under **Post Process Volume Settings** enable **Infinite Extent (Unbound)** for a global baseline. Leave it off for a local region.

- Tick the override checkbox beside each property. A higher **Priority** wins for competing settings at full weight. Equal priorities have undefined ordering.

- **Blend Radius** fades influence outside a bounded volume. **Blend Weight** scales its contribution from 0 to 1. A camera's own post process can further affect the result.

![Bounds / Fade radius · Priority / Order · Weight / 0–1](./assets/controls.svg)

- Override **Global Illumination → Method** and **Reflections → Method** for Lumen. Enable the required project rendering features first.

- Set **Project Settings → Rendering → Default Settings → Anti-Aliasing Method → Temporal Super-Resolution**. TSR is a renderer choice outside volume overrides. `r.ScreenPercentage 70` renders about 49% of native pixels before upscaling.
