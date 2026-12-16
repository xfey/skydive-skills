---
name: illustrator-inflated-icon
title: "3D and Materials: Extrude, Inflate, lighting and ray tracing"
description: "3D and Materials controls depth, surface curvature, light direction and render quality on editable paths."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [3D and Materials, Inflate, Extrude, lighting, ray tracing]
sources:
  - title: "Create 3D vector artwork"
    url: "https://helpx.adobe.com/illustrator/desktop/special-effects-styles/create-3d-graphics/create-3d-vector-artwork.html"
  - title: "3D and Materials panel options"
    url: "https://helpx.adobe.com/illustrator/desktop/special-effects-styles/create-3d-graphics/3d-materials-panel-options.html"
  - title: "Render 3D vector artwork"
    url: "https://helpx.adobe.com/illustrator/desktop/special-effects-styles/create-3d-graphics/render-3d-vector-artwork.html"
---

# 3D and Materials: Extrude, Inflate, lighting and ray tracing

Choose geometry before lighting. A flat face and a curved face reflect the same light differently.

1. **Extrude.** Select a filled path with **V**. In `Window > 3D and Materials` choose **Object > Extrude**. Increase **Depth** to extend the side walls behind a flat face.
2. **Inflate.** Switch to **Inflate** for a rounded surface. Drag the on-canvas rotation widget to inspect the profile. Narrow concavities limit the area available for rounding.

![Extrude and Inflate · Extrude · flat face and side walls · Inflate · rounded face](./assets/setup.svg)

3. **Aim the light.** In **Lighting**, drag the light on the sphere. **Intensity** controls brightness and **Softness** diffuses the lighting. Try 80% intensity and 60% softness as a starting point.
4. **Adjust reflections and shadows.** Raise **Ambient Light** to brighten shaded areas. Increase **Roughness** under **Materials** for broader, less distinct reflections.
5. **Render.** In **Render Settings** enable **Ray Tracing**. Use lower quality while editing and **High** for final rendering. Set raster resolution for the output size. Reopen the live effect in `Window > Appearance`.

![Place the main light · Upper left · tight highlight · Softer edge and ambient fill](./assets/result.svg)
