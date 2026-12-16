---
name: pixelmator-pro-effects-stack
title: "Effects order, masks and reusable presets"
description: "Reorder live filters and isolate one effect behind a dedicated layer mask."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Effects layer", "mask", "preset"]
sources:
  - title: "Add and manage effects in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-gb/guide/pixelmator-pro/pix6zmny4xl5/mac"
  - title: "Use effects presets in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-ca/guide/pixelmator-pro/pixbd56cea3f/mac"
  - title: "Color adjustments and effects layers"
    url: "https://support.pixelmator.com/pixelmator-pro-user-guide/work-with-layers/color-adjustments-and-effects-layers"
  - title: "Add and edit bitmap masks in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-gb/guide/pixelmator-pro/pix9feaf6a04/mac"
---

# Effects order, masks and reusable presets

1. Press `F`, click **Add Effect** and pick a category and effect. Direct effects stay editable on the selected content layers. Empty and color adjustments layers are excluded.

2. Drag effect blocks up or down. The pane processes from **bottom to top**. A blur above a pattern softens the pattern. A pattern added above the blur stays crisp.

3. Use `⇧⌘F` for an effects layer over the layers below. ⌥-click Add at the top of Effects to clip the new layer to a single base.

![Blur then pattern / Pattern then blur / Masked effect](./assets/diagram.svg)

4. To mask one effect independently, put only that effect on its own effects layer. Choose **Mask > Add Mask** in Layers. Paint black where the unfiltered composite should show.

5. Hold `⌃M` for the original. Control-click a layer for `Effects > Copy Effects`, then choose **Paste Effects** on the destination.

6. Use `More > Add Preset` above the thumbnails to save the whole combination. Click its thumbnail in the collection to reuse the settings.
