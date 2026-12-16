---
name: unreal-engine-render-sampling
title: "MRQ spatial samples, temporal slices and warm-up"
description: "Balance antialiasing, motion blur and the simulation history required by the first frame."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["MRQ", "Temporal Sample Count", "Engine Warm Up Count"]
sources:
  - title: "Epic Games · Cinematic Rendering Image Quality Settings in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/cinematic-rendering-image-quality-settings-in-unreal-engine?application_version=5.6"
---

# MRQ spatial samples, temporal slices and warm-up

**Movie Render Queue → job Settings → + Setting → Anti-Aliasing**

Balance antialiasing, motion blur and the simulation history required by the first frame.

- **Spatial Sample Count** jitters multiple renders at one instant. **Temporal Sample Count** evaluates subframes across the shutter interval.

- Spatial 2 × Temporal 8 gives 16 contributions per output frame. Extend animation and camera tracks before the first frame for samples falling outside the shot.

- When exceeding TAA's default eight positions, use **Override Anti-Aliasing → None** for MRQ accumulation or increase `r.TemporalAASamples` to the product for TAA.

![Spatial / Jitter · Temporal / Shutter · Warm-up / History](./assets/controls.svg)

- **Engine Warm Up Count** advances simulation before capture. Enable **Render Warm Up Frames** to submit those frames to the GPU for effects such as GPU particles.

- **Render Warm Up Count** builds temporal history at the same time sample. **Use Camera Cut for Warm Up** derives pre-roll from the extended Camera Cut section.
