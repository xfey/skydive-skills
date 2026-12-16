---
name: pixelmator-pro-adjustment-layers
title: "Color Adjustments layers, masks and presets"
description: "Isolate a grade to one layer, share it across a stack or save the controls for reuse."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Color Adjustments", "clipping", "presets"]
sources:
  - title: "Apply a color adjustment in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-au/guide/pixelmator-pro/hd2gpemy5qre/mac"
  - title: "Apply color adjustment presets in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-ca/guide/pixelmator-pro/pix20726fa4e/mac"
  - title: "Color adjustments and effects layers"
    url: "https://support.pixelmator.com/pixelmator-pro-user-guide/work-with-layers/color-adjustments-and-effects-layers"
---

# Color Adjustments layers, masks and presets

1. Select one or more content layers and press `A`. Changes in **Color Adjustments** remain editable on those layers. Empty layers and effects layers cannot receive them.

2. Choose `Insert > Color Adjustments` (⇧⌘A) or click **Add** atop the pane. The new row sits above the selection and affects everything below it.

3. Move that row below anything to exclude. For one target, ⌥-click **Add** to create a clipped adjustment or ⌥-click the boundary with its base.

![Direct edit / All layers below / Clipped to one](./assets/diagram.svg)

4. Add a mask to the adjustment layer and paint black where the original should show. Reduce layer opacity to attenuate all enabled corrections together.

5. With Color Adjustments active hold `⌃M` for the original or use `⌃C` for Split Comparison. Toggle the adjustment layer’s visibility to compare its entire contribution.

6. Choose a preset collection above the thumbnails, then `More > Add Preset`. Control-click a thumbnail to **Redefine** it. Use **Import** for a shared `.adjustments` file.
