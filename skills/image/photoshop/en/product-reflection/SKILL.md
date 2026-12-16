---
name: photoshop-product-reflection
title: "Mirror reflections with Flip Vertical and a gradient mask"
description: "Align a reflected copy to its contact edge and control falloff, opacity and blur separately."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [reflection, product photography, Flip Vertical, gradient mask]
sources:
  - title: "Transform options in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/crop-resize-transform/transform-manipulate-reshape/transformation-options-in-adobe-photoshop.html"
  - title: "Add and edit layer masks in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-masks/layer-masks/add-layer-masks.html"
  - title: "How to make Reflections in Photoshop - PhotoshopCAFE"
    url: "https://photoshopcafe.com/make-reflections-photoshop/"
---

# Mirror reflections with Flip Vertical and a gradient mask

A straight contact line needs one reflection plane. For an angled base, isolate the faces and align each reflection to its own contact edge.

1. Convert the isolated layer to a Smart Object. Duplicate with **Cmd+J** (Windows **Ctrl+J**), move the copy below the original and choose `Edit > Transform > Flip Vertical`.
2. With **Move (V)** hold **Shift** and drag straight down until the two bottom edges meet. At **100%** nudge away any gap with the arrow keys.
3. Add a white layer mask to the reflection. With **Gradient (G)** in **Classic Gradient** mode draw a white-to-black linear ramp away from the contact line. The drag length sets the fade distance.

![Contact line · Product, Vertical flip, Masked reflection](./assets/diagram.svg)

4. Select the image thumbnail. Apply `Filter > Blur > Gaussian Blur` at **1–2 px** for a 2000 px image. Set **Opacity 25–40%**.
5. For angled faces, mask each mirrored face separately and use `Edit > Transform > Distort` to meet both endpoints of its own baseline.

![Reflection mask · Contact, Halfway, Fade end](./assets/settings.svg)

![Studio reflection illustrated before and after](./assets/before-after.png)
