---
name: unreal-engine-material-blending
title: "Surface blend modes and shading models"
description: "Choose pixel coverage and lighting response independently in material settings."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Blend Mode", "Opacity Mask", "Shading Model"]
sources:
  - title: "Epic Games · Material Blend Modes in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/material-blend-modes-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Shading Models in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/shading-models-in-unreal-engine?application_version=5.6"
---

# Surface blend modes and shading models

**Material Editor → select main node → Details → Material**

Choose pixel coverage and lighting response independently in material settings.

- Set **Material Domain → Surface**. Blend Mode and Shading Model determine which inputs on the result node are active.

- **Opaque** covers the pixel. **Masked** tests Opacity Mask against **Opacity Mask Clip Value** and discards pixels below the threshold.

- **Translucent** uses fractional Opacity. Check the translucency Lighting Mode and overlapping surfaces for sorting and overdraw.

![Opaque / Full · Masked / Cutout · Translucent / Fractional](./assets/controls.svg)

- **Default Lit** exposes physical inputs. **Unlit** uses Emissive for visible color. **Clear Coat** adds a second specular layer with its own roughness.

- Use **Two Sided** to render back faces. **Two Sided Foliage** adds a transmission response driven by Subsurface Color for thin geometry.
