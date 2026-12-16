---
name: photoshop-focus-stacking
title: "Focus stacking with Auto-Align and Auto-Blend Layers"
description: "Register focus brackets, merge sharp regions with Stack Images and repair the generated masks."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [focus stacking, Auto-Blend Layers, macro, depth of field]
sources:
  - title: "Create composite images with extended depth of field | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-masks/blend-images/create-a-composite-with-extended-depth-of-field.html"
  - title: "Auto-align image layers in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-manage-layers/create-layer-compositions/align-image-layers.html"
  - title: "Focus stacking and Face-Aware Liquify — PhotoshopCAFE"
    url: "https://photoshopcafe.com/live-4-change-color-anything-photoshop-focus-stacking-face-aware-liquify/"
---

# Focus stacking with Auto-Align and Auto-Blend Layers

Shoot the same subject from near to far with overlapping sharp bands. Lock framing, aperture and exposure.

1. Choose `File > Scripts > Load Files into Stack`. Select the frames and leave **Create Smart Object after Loading Layers** off.
2. Select all the pixel layers. Run `Edit > Auto-Align Layers` with **Auto** to compensate for slight changes in magnification.
3. Group with **Cmd+G** (Windows **Ctrl+G**), duplicate the group with **Cmd+J** (Windows **Ctrl+J**) and hide the original group. Expand the copy and select its individual layers.

![Focus bands · Near, Far, Combined](./assets/diagram.svg)

4. Choose `Edit > Auto-Blend Layers`, then **Stack Images** with **Seamless Tones and Colors**. Leave transparent edges unfilled for cropping.
5. At **100%**, find a sharp donor in the aligned original group. Duplicate that frame above the blend, show it and **Option-click** (Windows **Alt-click**) **Add Layer Mask**. Paint white along the missed edge.

![Layers · Edge repair, Auto-Blend, Aligned originals](./assets/settings.svg)
