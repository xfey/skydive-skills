---
name: photoshop-blend-if-compositing
title: "Blend If for texture, shadows and specular highlights"
description: "Split the black and white handles to hide a texture in deep creases and let reflections shine through."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Blend If, Blending Options, texture, compositing, split sliders]
sources:
  - title: "Use advanced blending options in Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-manage-layers/apply-layer-effects/use-advanced-blending-options.html"
  - title: "Working with Layer Blend If Sliders in Adobe Photoshop - Retouching Academy"
    url: "https://retouchingacademy.com/working-with-layer-blend-if-sliders-in-adobe-photoshop/"
---

# Blend If for texture, shadows and specular highlights

Lay a print over folded fabric or a painted surface. One slider tests the print itself, the other tests the composite beneath it.

1. Select the print layer. Double-click the empty area beside its name or choose `Layer > Layer Style > Blending Options`. Set **Blend If** to **Gray**.
2. For artwork on white paper, move the **This Layer** white handle to **240**. Hold **Option** (Windows **Alt**) and drag its left half to **190**. The print fades from 190 to 240 and vanishes above 240. Skip this move if the print contains white ink you need to keep.

![This Layer white split removes bright paper while keeping dark ink](./assets/paper.svg)

3. On **Underlying Layer**, drag black to **20**, then **Option-drag** (Windows **Alt-drag**) its right half to **65**. Drag white to **235** and split its left half to **185**. The surface shows through the print in the darkest folds and brightest reflections.
4. From **65 to 185** this second slider leaves the print intact. Widen either split to soften a visible contour. To reconnect a pair, drag one half back onto the other.

![Underlying Layer split at 20 and 65 for folds, 185 and 235 for reflections](./assets/surface.svg)
