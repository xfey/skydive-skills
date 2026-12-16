---
name: sketch-glass-effect
title: "Glass optics and surface controls"
description: "Tune blur, distortion, edge depth and color fringing independently of glass brightness."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Glass", "Distortion", "Depth", "Chromatic aberration"]
sources:
  - title: "Glass"
    url: "https://www.sketch.com/docs/components-and-styles/styling/effects/glass/"
  - title: "Layer and Background Blur"
    url: "https://www.sketch.com/docs/components-and-styles/styling/effects/layer-and-background/"
---

# Glass optics and surface controls

Select the foreground surface and choose **Inspector → Effects → + → Glass**. Background shapes show through while foreground details remain clear.

- **Auto** supplies the standard frosted appearance for Apple interfaces. Switch to **Custom** for separate optical controls.

- Set **Blur** over a detailed background to soften it. Increase **Distortion** to bend the visible contours behind the surface.

![Behind-glass detail, refraction and edge highlights on three panes](./assets/glass-effect.svg)

- Use **Depth** for the perceived thickness at the blurred edges. **Chromatic aberration** adds colored fringes around contours.

- **Brightness** controls surface lightness. **Saturation** changes the intensity of transmitted colors. Double-click either slider to reset it.

- **Specular highlights** adds reflective sheen. For a plain frosted pane with uniform or progressive softening, **Background Blur** also offers saturation control.
