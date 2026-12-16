---
name: unreal-engine-environment-mixer
title: "Environment Light Mixer and sky capture"
description: "Coordinate directional sunlight, atmosphere, cloud shading and ambient sky updates."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Environment Light Mixer", "Sky Atmosphere", "Real Time Capture"]
sources:
  - title: "Epic Games · Environment Light mixer in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/environment-light-mixer-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Light Types and Their Mobility in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/light-types-and-their-mobility-in-unreal-engine?application_version=5.6"
---

# Environment Light Mixer and sky capture

**Window → Env. Light Mixer → Create Atmosphere Light 0**

Coordinate directional sunlight, atmosphere, cloud shading and ambient sky updates.

- Create **Sky Atmosphere** and a Directional Light. Enable **Atmosphere Sun Light** and use index 0 for the primary disc, 1 for the second.

- Rotate the directional light to change elevation and scattering together. Switch **Property Details** from Minimal to Normal or Normal+Advanced to expose more controls.

- Add **Sky Light**, choose Captured Scene and enable **Real Time Capture** on a supported Stationary or Movable sky light to update ambient lighting.

![Sun / Elevation · Sky Light / Capture · Cloud + fog / Layers](./assets/controls.svg)

- Add **Volumetric Cloud** and assign a volume material. Enable **Cast Cloud Shadows** on the atmosphere light to project cloud shading.

- From **Place Actors → Visual Effects** add Exponential Height Fog. Fog Density adjusts extinction and Fog Height Falloff controls vertical decay. Enable Volumetric Fog for local light scattering.
