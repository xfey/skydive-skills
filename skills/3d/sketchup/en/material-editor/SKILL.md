---
name: sketchup-material-editor
title: "Texture size, tint and opacity"
description: "Edit a material across its uses or copy it before changing its image and tile size."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Materials", "Colorize", "Opacity", "Texture Size"]
sources:
  - title: "SketchUp · Editing Materials"
    url: "https://help.sketchup.com/en/sketchup/editing-materials"
  - title: "SketchUp · Create Your Own Materials"
    url: "https://help.sketchup.com/en/creating-materials"
  - title: "SketchUp · Navigating the Materials Panel"
    url: "https://help.sketchup.com/en/navigating-materials-panel"
---

# Texture size, tint and opacity

Press `B` → **Materials → In Model**. Sample an applied material and open **Edit**. On macOS versions with the Colors panel, double-click the in-model swatch for its editor.

- Editing a material updates all its uses. Use **Copy** or create a separate material from the image if only selected faces should change.

- Enable **Use texture image** and set the physical width of one tile, such as `600mm`. The chain links width and height. Unlink to stretch one axis independently.

![300 mm  ·  four tiles · 600 mm  ·  two tiles](./assets/controls.svg)

- Use **Colorize** where available to tint the texture while preserving tonal detail. **Reset Color** restores the image colors. **Opacity** ranges from 0 transparent to 100 opaque.

- Choose an image editor in **SketchUp → Settings → Applications** (Windows **Window → Preferences → Applications**). Launch the external editor from the texture controls and save back to the opened image.

- For a different origin or angle on just one face, use its **Texture → Position** command. Global tile size belongs to the material, while placement belongs to the face.
