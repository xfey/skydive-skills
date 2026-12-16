---
name: blender-volume-scatter
title: "Volume Scatter density, phase direction and absorption"
description: "Bound a participating medium and tune optical thickness and forward scattering independently."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Volume Scatter", "Volume Absorption", "Anisotropy", "Cycles"]
sources:
  - title: "Blender 4.5 · Volume Scatter"
    url: "https://docs.blender.org/manual/en/4.5/render/shader_nodes/shader/volume_scatter.html"
  - title: "Blender 4.5 · Volume Absorption"
    url: "https://docs.blender.org/manual/en/4.5/render/shader_nodes/shader/volume_absorption.html"
  - title: "Blender 4.5 · World Environment"
    url: "https://docs.blender.org/manual/en/4.5/render/lights/world.html"
  - title: "Blender 4.5 · Volumes"
    url: "https://docs.blender.org/manual/en/4.5/render/cycles/render_settings/volumes.html"
---

# Volume Scatter density, phase direction and absorption

Scattering redirects light, while absorption removes energy. A bounded volume limits the distance traveled through the medium.

- In Cycles select a closed mesh. In the Shader Editor use **Shift+A → Volume Scatter** and connect it to **Material Output → Volume**. Disconnect Surface for an invisible boundary.

- For uniform white scattering optical depth is proportional to **Density × distance**. Doubling the volume dimensions calls for half the density to preserve comparable attenuation.

- With **Henyey-Greenstein**, **Anisotropy 0** scatters evenly. Positive values favor the incoming ray’s forward direction. Negative values favor backscatter.

![Incoming light travels to the right](./assets/controls.svg)

- Combine **Volume Absorption** and Volume Scatter with **Add Shader** before the Volume socket. Increase absorption for darker transmission without increasing scattered light.

- For textured densities reduce **Render Properties → Volumes → Step Rate Render** to sample finer variations. A world volume extends indefinitely and can block illumination from the environment.
