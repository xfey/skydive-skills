---
name: pixelmator-pro-quick-color-range
title: "Quick Selection, contiguous color and Select Color Range"
description: "Select by object edge, connected color or a sampled hue across separate regions."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Quick Selection", "Color Selection", "Range"]
sources:
  - title: "Make intelligent selections in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-gb/guide/pixelmator-pro/pixefcaa405e/mac"
  - title: "Keyboard shortcuts and gestures in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix71a3304c4/mac"
---

# Quick Selection, contiguous color and Select Color Range

1. Choose **Quick Selection** (`Q`). Drag over the interior. Texture and color guide the boundary. Reduce Brush Size before entering narrow areas.

2. Use `Tools > Select > Color Selection` (`W`) for connected pixels. Drag from a representative color and continue dragging to include more neighboring tones.

3. For disconnected patches choose `Edit > Select Color Range`. Click the canvas or the pane’s color well. Increase **Range** until the desired variations join the selection.

![Brush · Q / Connected · W / All matches](./assets/diagram.svg)

4. **Sample all layers** analyzes the visible composite. Deselect it to ignore other layers even when they obscure the active one.

5. Enable **Smooth edges** in either color-based tool to reduce stair steps. Narrow Range if similarly colored objects elsewhere are included.

6. For a local correction, keep the selection and switch to Quick Selection. ⇧-drag to add missed areas or ⌥-drag to remove spill.
