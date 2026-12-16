---
name: photoshop-select-and-mask-hair
title: "Select and Mask for hair refinement and local channel repair"
description: "Refine the main silhouette, then replace a difficult fringe with grayscale detail from a single channel."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [hair masking, Select and Mask, channels, translucent edges, Refine Hair]
sources:
  - title: "Refine hair selections in Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/make-selections/automatic-color-based-selections/make-improved-hair-selections.html"
  - title: "Refine selections in Photoshop"
    url: "https://helpx.adobe.com/photoshop/using/select-mask.html"
  - title: "Create and save alpha channel masks in Photoshop on desktop"
    url: "https://helpx.adobe.com/photoshop/using/saving-selections-alpha-channel-masks.html"
  - title: "Blend channels in Photoshop on desktop"
    url: "https://helpx.adobe.com/photoshop/using/channel-calculations.html"
  - title: "ps通道抠出复杂的头发教程 - 通道抠图 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/108109.html"
---

# Select and Mask for hair refinement and local channel repair

Use the selection tools for solid shapes. A high-contrast channel can recover the partial coverage of backlit strands or a sheer veil.

1. Choose `Select > Subject`, then `Select > Select and Mask` with **Option+Cmd+R** (Windows **Alt+Ctrl+R**). Try **Refine Hair**, then compare **On Black** and **On White** under **View**.
2. In **Edge Detection**, start with **Radius 1–3 px** at 100% zoom. Enable **Smart Radius** for a mix of hard shoulders and fine hair. With **Refine Edge Brush Tool (R)** trace just the disputed strip, crossing the outline. Leave **Smooth** and **Contrast** at 0 for wisps. Choose **Output To > Layer Mask**.

![Brush a narrow band that straddles strands and background](./assets/edge.svg)

3. For a missing tuft, **Shift-click** the new mask to disable it. In `Window > Channels` inspect Red, Green and Blue. Drag the clearest channel to **Create new channel**. On the copy, invert with **Cmd+I** (Windows **Ctrl+I**) if hair is dark against light.
4. Use **Cmd+L** (Windows **Ctrl+L**) for `Image > Adjustments > Levels`. Move the black and white inputs inward until background is black and solid hair is white. Keep gray in wisps.
5. Click RGB. In Layers **Shift-click** to re-enable the mask, then select its thumbnail. Use **Lasso (L)** with **Feather 1–2 px** around just the missing tuft, closing the loop through solid hair and clear background. Choose `Image > Apply Image`, same document, **Layer** set to **Merged**, **Channel** set to the edited copy, **Invert** off, **Blending Normal**, **Opacity 100%**. Deselect with **Cmd+D** (Windows **Ctrl+D**). Only the selected mask patch changes.

![Grayscale channel polarity and the repaired portion of the mask](./assets/channel.svg)
