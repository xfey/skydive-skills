---
name: sketchup-face-styles
title: "Face styles and Ambient Occlusion"
description: "Choose inspection and presentation modes and control the reach of contact shading."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Face Style", "X-Ray", "Ambient Occlusion", "Monochrome"]
sources:
  - title: "SketchUp · Face Styles"
    url: "https://help.sketchup.com/en/face-style"
  - title: "SketchUp · Creating and Editing a Style"
    url: "https://help.sketchup.com/en/sketchup/creating-and-editing-style"
  - title: "SketchUp · Edge Styles"
    url: "https://help.sketchup.com/en/sketchup/edge-styles"
---

# Face styles and Ambient Occlusion

**View → Face Style** changes how faces render. **Wireframe** displays lines only. **Hidden Line** draws opaque unshaded faces that conceal geometry behind them.

- **Shaded** shows material colors. **Shaded with Textures** adds image tiles. **Monochrome** substitutes style front/back colors to expose reversed faces under paint.

- **X-Ray** makes faces translucent for selecting obscured entities. Turn it off to judge actual material opacity. **Back Edges** (`K`) offers dashed internal references with opaque faces.

![Short contact distance · Wide occlusion band](./assets/controls.svg)

- **Styles → Edit → Face Settings → Ambient Occlusion** (2024+, new graphics engine) adds shading at contacts and recesses. It works independently of geographic sun direction.

- Increase **Distance** to spread shading farther from corners. **Intensity** deepens the effect. Use color controls to tint it. Excess distance can darken entire narrow recesses.

- Where available, **Distance Multiplier** keeps the effect visible farther from the camera. Evaluate from the saved camera and update the style to retain the settings.
