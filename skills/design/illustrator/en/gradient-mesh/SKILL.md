---
name: illustrator-gradient-mesh
title: "Gradient Mesh: point placement, handles and highlight width"
description: "Gradient Mesh distributes color through editable points and patches, with direction handles controlling the shape of transitions."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Gradient Mesh, mesh points, shading, highlights]
sources:
  - title: "Create mesh objects"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/create-and-edit-meshes/create-mesh-objects.html"
  - title: "Edit mesh objects"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/create-and-edit-meshes/edit-mesh-objects.html"
---

# Gradient Mesh: point placement, handles and highlight width

Each crossing carries color. The curves connecting crossings determine how that color spreads across the surface.

1. **Set density.** Select a filled path and choose `Object > Create Gradient Mesh`. Start with a sparse grid such as **4 rows × 4 columns**. Additional lines give local control but affect neighboring patches.
2. **Choose Appearance.** **Flat** retains the original color. **To Center** and **To Edge** add white toward the center or perimeter according to the **Highlight** percentage.

![Gradient Mesh · 4 × 4 patches · Mesh lines follow the contour · Color one intersection](./assets/setup.svg)

3. **Assign colors.** Use **Mesh (U)** to select a crossing. Drag a swatch from `Window > Swatches` onto a point for a local change or into a patch for a broader area.
4. **Shape a highlight.** With **Direct Selection (A)** move adjacent darker points closer to a light point for a narrower transition. Drag direction handles along the desired contour. Keep neighboring mesh lines from crossing.
5. **Refine density.** Click with **U** to insert a point. **Shift**-click to sample the existing mesh color at that position. **Option**-click (Windows **Alt**-click) a point to remove it.

![Mesh point spacing and direction handles · Wide transition between points · Closer points narrow the highlight](./assets/result.svg)
