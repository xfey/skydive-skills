---
name: photoshop-camera-raw-series
title: "Camera Raw synchronization and independent Smart Object copies"
description: "Transfer shared corrections across a shoot and develop two independent renderings of one frame."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Camera Raw, Synchronize, filmstrip, raw Smart Object]
sources:
  - title: "Open, process, and save images in Adobe Camera Raw | Camera Raw"
    url: "https://helpx.adobe.com/camera-raw/desktop/get-started/overview-and-setup/navigate-open-save-images-camera.html"
  - title: "Manage Adobe Camera Raw settings | Camera Raw"
    url: "https://helpx.adobe.com/camera-raw/desktop/get-started/overview-and-setup/camera-raw-settings.html"
  - title: "Duplicate Smart Objects in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-manage-layers/smart-objects/duplicate-an-embedded-smart-object.html"
---

# Camera Raw synchronization and independent Smart Object copies

Work in groups shot under the same light. Exposure and local masks can vary from frame to frame even with fixed white balance.

1. Select several raw files in `File > Open`. Click one reference thumbnail in the Camera Raw filmstrip and correct **White Balance**, **Optics** and the tone curve.
2. With the reference active, press **Cmd+A** (Windows **Ctrl+A**) in the filmstrip. Choose **Sync Settings** from the filmstrip menu. Include white balance, curve and lens corrections, leaving crop, exposure and masks unchecked.
3. Select one frame alone and set exposure. Hold **Shift** and click **Open Object** to carry raw settings into Photoshop.

![Raw development · Reference, Synced frames, Independent edit](./assets/diagram.svg)

4. Choose `Layer > Smart Objects > New Smart Object via Copy`. Double-click the new thumbnail, change **Highlights** and click **OK**. Only the copy updates.
5. **Option-click** (Windows **Alt-click**) **Add Layer Mask** on the copy and paint white to reveal the second rendering locally. For shared raw edits, duplicate with **Cmd+J** (Windows **Ctrl+J**) instead.

![Edit scope · White balance, Exposure, Local highlights](./assets/settings.svg)
