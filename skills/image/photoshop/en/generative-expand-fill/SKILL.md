---
name: photoshop-generative-expand-fill
title: "Generative Expand and Generative Fill selection controls"
description: "Set the generation area with crop handles or a selection, compare variations and refine the generated layer mask."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Generative Expand, Generative Fill, outpainting, Firefly]
sources:
  - title: "Generative Expand in Photoshop on desktop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-open-import-images/create-images/explore-beyond-the-canvas-with-generative-expand.html"
  - title: "Use Generative Fill in Photoshop on desktop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-open-import-images/create-images/edit-images-with-generative-fill.html"
  - title: "How to Resize a photo to any size and fill the overcrop with Generative Expand in Photoshop - PhotoshopCAFE"
    url: "https://photoshopcafe.com/how-to-resize-a-photo-to-any-size-and-fill-the-overcrop-with-generative-expand-in-photoshop/"
---

# Generative Expand and Generative Fill selection controls

**Generative Expand** fills new canvas area. **Generative Fill** edits an active selection. Both require an internet connection and an account with access to generative features.

1. With **Crop (C)** set **Ratio** or clear the constraint. Drag one or more handles outside the canvas. Choose **Generative Expand** in the contextual task bar.
2. For a local edit, select the target with **Lasso (L)** and include a narrow margin of surrounding pixels. Choose **Generative Fill**. Show the controls with `Window > Contextual Task Bar`.
3. Leave the prompt blank to continue surrounding content or remove a selection’s contents. Describe the desired content when adding or replacing an element. Click **Generate**.

![Generation area · Original bounds, Expanded canvas, Local selection](./assets/diagram.svg)

4. Select the generated layer. In **Properties**, switch variations to compare edges and perspective. Generate again to request another set for the same region.
5. Paint black on the generated layer mask to recover original pixels. For a localized seam, select just that transition and run **Generative Fill** on a separate layer.

![Generative controls · Selection, New canvas, Layer mask](./assets/settings.svg)
