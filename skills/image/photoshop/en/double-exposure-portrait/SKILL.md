---
name: photoshop-double-exposure-portrait
title: "Double exposure with Screen, clipping masks and layer masks"
description: "Constrain a second exposure to base-layer transparency and control highlight overlap with Levels and a mask."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [double exposure, Screen, clipping mask, silhouette]
sources:
  - title: "Blending mode descriptions in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/repair-retouch/adjust-light-tone/blending-mode-descriptions.html"
  - title: "Create and manage clipping masks in Photoshop on desktop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-masks/layer-masks/create-and-manage-clipping-masks.html"
  - title: "How to make Double Exposure with custom brushes in Photoshop - PhotoshopCAFE"
    url: "https://photoshopcafe.com/how-to-make-double-exposure-with-custom-brushes-in-photoshop/"
---

# Double exposure with Screen, clipping masks and layer masks

**Screen** combines normalized channel values as **1 − (1 − A)(1 − B)**. Black leaves the other image unchanged, white produces white. Dark regions in the base show the most detail from the overlay.

1. Define the silhouette with `Select > Subject` and **Add Layer Mask**. Put a **Solid Color** fill below it to control the area outside the mask.
2. Place the second exposure above it with `File > Place Embedded`. Press **Option+Cmd+G** (Windows **Alt+Ctrl+G**) for **Create Clipping Mask**. Set the upper layer to **Screen**.
3. Press **Cmd+T** (Windows **Ctrl+T**) to position the overlay independently. Align its darker areas with details that should remain visible in the base.

![Screen blend · Base silhouette, Second exposure, Double exposure](./assets/diagram.svg)

4. Add a mask to the upper layer. Black reveals the base, gray reduces overlap and white restores the full blend. Use **10–20% Flow** for gradual transitions.
5. To suppress a gray veil, select the upper Smart Object thumbnail and press **Cmd+L** (Windows **Ctrl+L**) for **Levels**. Raise the black input toward **15–30** to make faint shadows neutral in Screen.

![Layers · Second exposure, Base image, Solid Color](./assets/settings.svg)

![Double exposure illustrated before and after](./assets/before-after.png)
