---
name: illustrator-inflated-icon
title: "Light and render an inflated 3D icon"
description: "Compare Inflate and Extrude on a flat emblem, then balance highlights, ambient light and ray tracing."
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

# Light and render an inflated 3D icon

A wide star with rounded corners leaves room for a soft highlight. Very narrow cutouts can disappear as the surface inflates.

1. Select the filled path and open `Window > 3D and Materials`. In **Object** try **Extrude** with **Depth 20 pt** for a flat face and visible side walls.
2. Switch to **Inflate** for a rounded face. Adjust the on-canvas rotation widget slightly to reveal the volume. Keep the recessed parts open.

![Two treatments of the same star · Extrude · flat face and side walls · Inflate · rounded face](./assets/setup.svg)

3. Under **Materials** use the default base material. Under **Lighting** drag the light to the upper left and start at **Intensity 80%**, **Softness 60%**.
4. Increase **Ambient Light** if the shadow side loses color. Reduce softness for a sharper highlight or increase it to diffuse the edge.
5. Open **Render Settings**, enable **Ray Tracing**, set **Quality > High** and click **Render**. Check the raster resolution there before exporting a large icon.

![Place the main light · Upper left · tight highlight · Softer edge and ambient fill](./assets/result.svg)
