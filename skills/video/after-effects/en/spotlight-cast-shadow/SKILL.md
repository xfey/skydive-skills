---
name: after-effects-spotlight-cast-shadow
title: "Classic 3D lights, shadow casting and reception"
description: "Control spot coverage, projection offset, shadow darkness and diffusion across 3D layers."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Spot", "Casts Shadows", "Accepts Shadows", "Classic 3D"]
sources:
  - title: "Cameras, lights, and points of interest in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-layers/camera-layer/cameras-lights-points-interest.html"
  - title: "Use 3D layers in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-layers/3d-layers/3d-layers.html"
---

# Classic 3D lights, shadow casting and reception

A shadow requires a light that casts shadows, a casting 3D layer and a receiving 3D surface. Their spacing and the light angle determine the offset.

1. In **Classic 3D**, enable both layer cubes. Position the receiver beyond the caster along the light direction. For a front light, try a caster at Z **0** and a receiver at Z **150**.

2. Choose `Layer > New > Light`, set **Light Type > Spot** and enable **Casts Shadows**. Try **Cone Angle 90°**, **Cone Feather 50%**.

![Three shadow controls · Light · Caster · Receiver](./assets/diagram.svg)

3. In **Top** and **Front** views, move the light off axis and aim **Point of Interest** toward the caster. Increase **Cone Angle** for coverage and **Cone Feather** to soften the illumination boundary.

4. Press **AA** on the caster and set **Material Options > Casts Shadows** to **On**. On the receiver enable **Accepts Shadows** and **Accepts Lights**. An intervening 2D layer can separate the 3D groups.

5. Under **Light Options** start with **Shadow Darkness 40–70%** and **Shadow Diffusion 5–30 px**. Diffusion softens the projected edge independently of cone feathering.
