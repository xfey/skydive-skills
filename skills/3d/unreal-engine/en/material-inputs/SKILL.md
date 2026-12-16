---
name: unreal-engine-material-inputs
title: "Material graph inputs and packed PBR channels"
description: "Route color, linear masks and normals into the Default Lit surface model."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Material Editor", "Base Color", "ORM", "Normal"]
sources:
  - title: "Epic Games · Material Inputs in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/material-inputs-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Texture Asset Editor in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/texture-asset-editor-in-unreal-engine?application_version=5.6"
---

# Material graph inputs and packed PBR channels

**Material Editor → Material Graph → main material node**

Route color, linear masks and normals into the Default Lit surface model.

- Drag texture assets onto the graph to create samples. Connect color RGB to **Base Color**. Keep baked highlights out of the input.

- For an ORM map disable sRGB. Connect R to **Ambient Occlusion**, G to **Roughness**, B to **Metallic**. Confirm the source packing order.

- Roughness runs from sharp at 0 to broad at 1. For unmixed surfaces use Metallic 0 for dielectrics and 1 for metals.

![R / Occlusion · G / Roughness · B / Metallic](./assets/controls.svg)

- **Specular** at 0.5 corresponds to about 4% normal-incidence reflectance for common dielectrics. Use a Normal sampler for tangent-space **Normal**.

- Multiply RGB by a scalar into **Emissive Color** for values above 1. Use **Apply** to update the material in the level.
