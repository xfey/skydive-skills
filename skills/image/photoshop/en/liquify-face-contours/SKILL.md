---
name: photoshop-liquify-face-contours
title: "Liquify face controls, freeze masks and local reconstruction"
description: "Adjust detected facial features and reshape contours with controlled brush pressure and protected regions."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Liquify, Face-Aware Liquify, Freeze Mask, Forward Warp]
sources:
  - title: "Apply distortions with Liquify filter in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/effects-filters/artistic-stylize-filters/use-liquify-to-distort-an-image.html"
  - title: "Freeze and thaw areas in Liquify filter in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/effects-filters/artistic-stylize-filters/freeze-or-thaw-areas.html"
  - title: "Face Aware Liquify in photoshop, change a face to look like someone else - PhotoshopCAFE"
    url: "https://photoshopcafe.com/tutorials/face-aware-liquify-photoshop-CC-change-face-look-like-someone-else"
---

# Liquify face controls, freeze masks and local reconstruction

Face controls act on detected features. Brush tools move pixels within the brush footprint. A freeze mask protects areas from distortion.

1. Choose `Layer > Smart Objects > Convert to Smart Object`. Press **Shift+Cmd+X** (Windows **Shift+Ctrl+X**) for `Filter > Liquify`. Face detection uses the GPU.
2. Choose **Face Tool (A)** and use **Face-Aware Liquify > Select Face** to target one face. Drag on-image handles or adjust the corresponding sliders. Link the eye controls to edit both sides together.
3. Paint protected regions with **Freeze Mask (F)**. Use **Thaw Mask (D)** to release part of the mask. Toggle **Show Mask** to inspect the boundaries.

![Contour control · Original edge, Frozen region, Forward Warp](./assets/diagram.svg)

4. **Forward Warp (W)** pushes pixels along the drag. Use a brush wider than the contour change and start with **Pressure 10–20**. Lower **Density** to soften the influence near the rim.
5. Use **Reconstruct (R)** to brush back local distortion or **Restore All** to reset the mesh. Toggle **Preview** before committing. Double-click **Liquify** under **Smart Filters** to revise.

![Liquify tools · A, F · D, W · R](./assets/settings.svg)
