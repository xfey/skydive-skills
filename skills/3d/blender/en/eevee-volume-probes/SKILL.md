---
name: blender-eevee-volume-probes
title: "EEVEE volume probe resolution, bias and light baking"
description: "Distribute diffuse lighting samples in space and distinguish grid leaks from bake noise."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["EEVEE", "Light Probe Volume", "Irradiance", "Bake"]
sources:
  - title: "Blender 4.5 · Light Probe Volume"
    url: "https://docs.blender.org/manual/en/4.5/render/eevee/light_probes/volume.html"
  - title: "Blender 4.5 · Light Probes"
    url: "https://docs.blender.org/manual/en/4.5/render/eevee/light_probes/index.html"
---

# EEVEE volume probe resolution, bias and light baking

A volume probe stores indirect diffuse light on a 3D grid. Outside baked coverage EEVEE falls back to world diffuse lighting.

- Choose **EEVEE**. In Object Mode add **Shift+A → Light Probe → Volume**. Scale the bounds to cover receiving surfaces and align grid axes with major boundaries.

- In **Object Data → Bake → Resolution** set X, Y and Z independently. **8 × 8 × 4** gives 256 capture points. Doubling all axes gives eight times as many.

- Increase **Bake Samples** to reduce noise per capture. For missing spatial transitions increase grid resolution locally or add a smaller probe around that region.

![Spatial sampling on one grid slice](./assets/controls.svg)

- Choose **Object Data → Bake → Bake Light Cache**. Under **Viewport Display → Data** inspect the captured diffuse samples. After moving the probe or changing static lighting, delete and rebuild its cache.

- Raise **Normal Bias** in small increments for leakage across thin surfaces. Excessive **View Bias** makes diffuse lighting change with the camera. Fix misplaced samples before increasing bias.
