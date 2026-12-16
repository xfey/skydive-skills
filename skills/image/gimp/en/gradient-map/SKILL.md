---
name: gimp-gradient-map
title: "Gradient Map tonal colorization"
description: "Assign a gradient to brightness values independently of image coordinates."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Gradient Map", "Intensity", "Color ramp", "Mapped tones", "Paint & Type"]
sources:
  - title: "GIMP 3.0 — Gradient Map"
    url: "https://docs.gimp.org/3.0/en/plug-in-gradmap.html"
  - title: "GIMP 3.0 — Gradients Dialog"
    url: "https://docs.gimp.org/3.0/en/gimp-gradient-dialog.html"
---

# Gradient Map tonal colorization

A gradient fill follows a line or shape. Gradient Map looks up each pixel by its intensity.

`Colors > Map > Gradient Map`

1. First choose a gradient in `Windows > Dockable Dialogs > Gradients`. The command uses the active resource immediately.
2. Set the dark-end color on the left and bright-end color on the right. Put a third stop near the center for midtones.
3. Run the map on a duplicate RGB layer. Existing shadows and highlights determine where the colors appear.

![Intensity · Color ramp · Mapped tones](./assets/diagram.svg)

4. For smoother transitions increase working precision before making strong tonal edits. Move gradient stops and rerun on a fresh source to reposition color bands.
5. Lower the mapped layer’s opacity for a partial result. Use a mask to preserve original color locally.
