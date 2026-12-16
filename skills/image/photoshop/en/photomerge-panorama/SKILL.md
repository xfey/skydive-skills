---
name: photoshop-photomerge-panorama
title: "Photomerge projections, alignment and seam masks"
description: "Compare projection modes, compensate for edge falloff and edit the transition between overlapping frames."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Photomerge, panorama, cylindrical, seams]
sources:
  - title: "Create panoramic images with Photomerge in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/repair-retouch/clean-restore-images/create-panoramic-images-with-photomerge.html"
  - title: "Create panoramic images with Photomerge in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/repair-retouch/clean-restore-images/get-started-with-photomerge.html"
  - title: "LFL #77 How to make Panoramas in Photoshop and Lightroom Masterclass - PhotoshopCAFE"
    url: "https://photoshopcafe.com/lfl-77-make-panoramas-photoshop-lightroom-masterclass/"
---

# Photomerge projections, alignment and seam masks

Overlap adjacent frames by about **40%**. Lock exposure and white balance. Rotate around the lens entrance pupil to reduce foreground parallax.

1. Choose `File > Automate > Photomerge`. Browse to one sweep and enable **Blend Images Together**.
2. **Auto** selects a layout. **Perspective** uses a central frame as reference. **Cylindrical** reduces end stretching in wide sweeps. **Spherical** suits multiple rows. **Reposition** shifts frames without scaling.
3. Enable **Vignette Removal** for residual corner darkening. Leave **Content Aware Fill Transparent Areas** off to inspect the projected bounds before cropping.

![Stitching · Overlap 40%, Split figure, Seam rerouted](./assets/diagram.svg)

4. **Shift-click** adjacent mask thumbnails to disable them temporarily. Identify the frame with the intact detail, then re-enable both masks.
5. Paint white on the preferred mask and black inside the same area on the competing mask. Retain a small overlap to prevent transparent seams. Crop with **C**.

![Projection · Perspective, Cylindrical, Spherical](./assets/settings.svg)
