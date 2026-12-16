---
name: pixelmator-pro-repair-layer
title: "Repair spots and objects on a separate layer"
description: "Sample visible detail into editable repair patches without painting on the source."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Repair", "Sample all layers", "object removal"]
sources:
  - title: "Repair and clone areas in an image in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-gb/guide/pixelmator-pro/pixc5f9d789e/mac"
  - title: "Keyboard shortcuts and gestures in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix71a3304c4/mac"
---

# Repair spots and objects on a separate layer

1. Select the source layer, add an empty layer above it with `⇧⌘N` and choose **Repair** (`R`) in Tools.

2. Turn on **Sample all layers** in Repair. Visible layers supply color, lighting and texture. The selected empty layer receives the patch.

3. Hide unrelated overlays before sampling. A visible caption or border near a defect can be copied into the repair.

![Mark defect / Sample surround / New patch](./assets/diagram.svg)

4. Set **Brush Size** just larger than a spot and click once. For a longer object drag across its full width, including any thin colored rim.

5. Work separately on either side of a strong boundary. Use **Clone** (`O`, ⌥-click a source) for a straight seam that Repair keeps bending.

6. Toggle the patch layer’s visibility to compare. Erase a failed patch on that layer or mask it to restore the source locally.
