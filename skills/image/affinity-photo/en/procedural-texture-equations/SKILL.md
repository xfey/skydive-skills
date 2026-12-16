---
name: affinity-photo-procedural-texture-equations
title: "Procedural Texture channels and Equations coordinates"
description: "Write a live channel expression or remap pixel coordinates with a parameterized distortion."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Custom Inputs", "Cartesian", "Procedural Texture", "Equations", "Wrap"]
sources:
  - title: "Affinity Photo 2 · Procedural Texture"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Filters/filter_proceduraltexture.html"
  - title: "Affinity Photo 2 · Equations"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Filters/filter_equations.html"
  - title: "Affinity Photo 2 · Distortion filters"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Filters/distortionFilters.html"
---

# Procedural Texture channels and Equations coordinates

Write a live channel expression or remap pixel coordinates with a parameterized distortion.

1. In **Layers > Live Filters > Procedural Texture**, add a line in **Equations**. Target R alone and enter `1-R` to invert normalized red while leaving green, blue and alpha untouched.

2. Add a 0–1 slider named `a` under **Custom Inputs**. Replace the expression with `R*(1-a)` for adjustable attenuation. Relative coordinates `rx` and `ry` let canvas dragging shift a procedural pattern’s origin.

![Procedural Texture channels and Equations coordinates · Procedural Texture · Equations · Wrap](./assets/controls.svg)

3. For a pixel transform use **Filters > Distort > Equations** on a pixel copy. In **Cartesian**, enter `x+20*a` in the x field and `y` in the y field. **Parameter A** changes horizontal sampling.

4. **Polar** uses radius and angle. For out-of-bounds samples choose **Wrap** to tile, **Mirror** to reflect or **Repeat** to extend edge pixels. Applying Equations commits the transform.
