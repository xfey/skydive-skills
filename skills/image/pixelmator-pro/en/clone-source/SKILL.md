---
name: pixelmator-pro-clone-source
title: "Clone with a fixed source or aligned offset"
description: "Control where each stroke starts and how copied texture blends into its destination."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Clone", "Fix source position", "aligned"]
sources:
  - title: "Repair and clone areas in an image in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-gb/guide/pixelmator-pro/pixc5f9d789e/mac"
  - title: "Keyboard shortcuts and gestures in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix71a3304c4/mac"
---

# Clone with a fixed source or aligned offset

1. Choose **Clone** (`O`). ⌥-click the sample point or drag the crosshair there. Enable **Show source marker** to track the sampled region.

2. Deselect **Fix source position** for aligned cloning. Each new stroke keeps the original source-to-destination offset.

3. For example, start 40 px right of the sample. A later stroke reads 40 px left of the new pointer. This keeps a continuous pattern registered.

![Source marker / Fixed start / Offset preserved](./assets/diagram.svg)

4. Select **Fix source position** for non-aligned cloning. Every new stroke begins at the original marker, useful for repeating the same detail.

5. Brush Size limits coverage. Softness blends the perimeter. Lower Opacity mixes in the destination. Open the menu next to Opacity to change Blend Mode.

6. For independent patches select a new layer (`⇧⌘N`) and enable **Sample all layers**. Reset the source with ⌥-click when crossing to a different texture.
