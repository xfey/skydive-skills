---
name: illustrator-gradient-mesh
title: "Model a glossy bead with Gradient Mesh"
description: "Shape a highlight with mesh handles and keep reflected light separate from the core shadow."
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

# Model a glossy bead with Gradient Mesh

Use a simple coral circle for the bead. A sparse mesh makes it easier to move the light without creating ripples.

1. Select the circle and choose `Object > Create Gradient Mesh`. Start with **4 Rows**, **4 Columns**, **Appearance > Flat** to retain the base color.
2. Use **Mesh (U)** to select the interior intersection above and left of center. Drag pale peach from `Window > Swatches` onto that point. A drop inside a patch colors a broader area.

![Plan the light on a 4 × 4 mesh · Curves follow the surface · Place a pale point off center](./assets/setup.svg)

3. Set the lower-right interior point to burgundy. Color the rim on that side a lighter red to suggest light bouncing back.
4. With **Direct Selection (A)** shorten the handles around the peach point to tighten the glint. Keep neighboring mesh lines flowing in the same direction.
5. Add a support point with **U** where the transition needs a sharper edge. **Option**-click (Windows **Alt**-click) a redundant mesh point to remove it.

![Control the width of the reflection · Dark interior and lighter rim · Shorter handles focus the glint](./assets/result.svg)
