---
name: pixelmator-pro-perspective-transform
title: "Skew, Distort and Perspective Transform"
description: "Move individual corners or adjust converging edges with a live four-point effect."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Transform", "Skew", "Perspective Transform"]
sources:
  - title: "Transform a layer in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix57476609d/mac"
  - title: "Other effects in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-ca/guide/pixelmator-pro/pix5p2wyz83g/mac"
  - title: "Keyboard shortcuts and gestures in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix71a3304c4/mac"
---

# Skew, Distort and Perspective Transform

1. Select a layer and choose `Edit > Transform`. Resize keeps a rectangular box. Enable **Constrain proportions** to lock its aspect ratio.

2. ⇧⌘-drag a transform handle for **Skew**. A corner moves one vertex. A midpoint slants the adjacent pair with the opposite edge pinned.

3. ⌘-drag for **Distort** to position a corner freely. Watch the other edges when a midpoint crosses the opposite side because that can flip the layer.

![Skew / Free corner / Perspective](./assets/diagram.svg)

4. ⌥⇧⌘-drag a corner in Transform to switch to **Perspective**. Use a corner for convergence or a midpoint for slant. Click Done to apply the transformation.

5. For adjustable four-corner placement use `Effects (F) > Add Effect > Other > Perspective Transform`. Activate the effect rope and place the four corners on the target plane.

6. Reopen Effects to reposition the handles. Perspective in Transform converts text into shapes. Use the effect to keep text editable.
