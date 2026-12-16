---
name: photoshop-group-portrait-blink
title: "Auto-Align Layers and Difference for local frame repair"
description: "Align neighboring frames, verify local registration and mask in a replacement detail for repairs such as closed eyes."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [group portrait, blink, Auto-Align Layers, Difference]
sources:
  - title: "Combine images into group portrait in Photoshop on desktop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-masks/blend-images/combine-multiple-images-into-group-portrait.html"
  - title: "Auto-align image layers in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-manage-layers/create-layer-compositions/align-image-layers.html"
  - title: "Blending mode descriptions in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/repair-retouch/adjust-light-tone/blending-mode-descriptions.html"
---

# Auto-Align Layers and Difference for local frame repair

Choose two frames with similar lighting and viewpoint. Auto-Align corrects camera movement. A moving subject may still need local registration.

1. Choose `File > Scripts > Load Files into Stack`. Put the donor above the base. Select both and choose `Edit > Auto-Align Layers`. Use **Reposition** for translation only or **Auto** for perspective changes.
2. Set the upper layer to **Difference**. Matching pixels turn black. At **100%**, use **Move (V)** and arrow keys to minimize double edges around the repair.
3. For residual rotation, press **Cmd+T** (Windows **Ctrl+T**) and rotate around a stable landmark. For blink repair, align the nose bridge and temples. Restore **Normal**.

![Frame registration · Blink, Donor mask, Eyes restored](./assets/diagram.svg)

4. **Option-click** (Windows **Alt-click**) **Add Layer Mask**. Paint white over both eyes with **Brush (B)**, keeping the transition on uninterrupted skin, clear of eyelids and glasses.
5. If the patch is brighter, add **Curves** and clip it with **Option+Cmd+G** (Windows **Alt+Ctrl+G**). Match the skin on both sides of the mask.

![Alignment landmarks · Background, Temples, Eye sockets](./assets/settings.svg)
