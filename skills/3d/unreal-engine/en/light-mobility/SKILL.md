---
name: unreal-engine-light-mobility
title: "Light mobility and baked contributions"
description: "Choose which light properties may change during play and which need a lighting build."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Mobility", "Static", "Stationary", "Movable"]
sources:
  - title: "Epic Games · Light Types and Their Mobility in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/light-types-and-their-mobility-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Virtual Shadow Maps in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/virtual-shadow-maps-in-unreal-engine?application_version=5.6"
---

# Light mobility and baked contributions

**Select light → Details → Transform → Mobility**

Choose which light properties may change during play and which need a lighting build.

- **Static** fixes transform, color and intensity. With static lighting enabled, choose **Build → Build Lighting Only** after changing baked lighting.

- **Stationary** keeps the transform fixed but supports runtime color and intensity changes. Baked indirect light retains its built contribution.

- Use **Optimization Viewmodes → Stationary Light Overlap** to find exhausted shadow channels. At most four overlapping stationary lights can share precomputed shadow channels, sometimes fewer.

![Static / Bake · Stationary / Vary intensity · Movable / Transform](./assets/controls.svg)

- **Movable** allows transform changes. Limit local attenuation radius and shadow casters to control dynamic shadow work.

- Lumen GI hides precomputed lightmaps. A fully dynamic Lumen scene needs Stationary or Movable light sources for direct illumination.
