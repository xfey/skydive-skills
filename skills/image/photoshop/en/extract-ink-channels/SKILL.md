---
name: photoshop-extract-ink-channels
title: "Line art extraction with inverted channels and Solid Color"
description: "Turn paper brightness into an inverted ink mask and color the strokes with a Solid Color layer."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [line art, Channels, transparent ink, scanned drawing]
sources:
  - title: "Create alpha channel masks in Photoshop on desktop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-masks/layer-masks/create-alpha-channel-masks.html"
  - title: "Add and edit layer masks in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-masks/layer-masks/add-layer-masks.html"
  - title: "抠图章，五步快速抠出文章上的印章 - 其它抠图 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2017/145613.html"
---

# Line art extraction with inverted channels and Solid Color

For dark lines on white, mask opacity equals **1 − channel value / 255** in 8-bit mode. Gray edges retain partial coverage. Threshold would discard these intermediate tones.

1. Open `Window > Channels`. Inspect Red, Green and Blue individually and duplicate the channel with the best paper-to-ink contrast by dragging it to the new channel icon.
2. Select the duplicate alone and press **Cmd+L** (Windows **Ctrl+L**) for **Levels**. Move the white input to the background peak and the black input toward the darkest strokes. Preserve gray transitions at the edges.
3. Press **Cmd+I** (Windows **Ctrl+I**) to invert. **Cmd-click** (Windows **Ctrl-click**) the channel thumbnail to load the white strokes. Restore the RGB composite and hide the extra channel.

![Ink extraction · Scan, Inverted channel, Colored ink](./assets/diagram.svg)

4. Choose `Layer > New Fill Layer > Solid Color` and pick the ink color. Hide the scan. The selection becomes a mask with partial coverage on light strokes.
5. Place a colored layer below to reveal leftover paper haze. Clean it on the mask with black, then hide the test layer for transparent PNG output.

![Mask values · Paper, Light pencil, Ink](./assets/settings.svg)
