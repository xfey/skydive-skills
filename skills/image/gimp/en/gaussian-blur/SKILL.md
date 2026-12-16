---
name: gimp-gaussian-blur
title: "Gaussian Blur axes and edge sampling"
description: "Control horizontal and vertical spread, edge handling and contrast protection."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Gaussian Blur", "Hard edge", "Even spread", "X only", "Filters"]
sources:
  - title: "GIMP 3.0 — Gaussian Blur"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-gaussian-blur.html"
  - title: "GIMP 3.0 — Selective Gaussian Blur"
    url: "https://docs.gimp.org/3.0/en/gimp-filter-gaussian-blur-selective.html"
---

# Gaussian Blur axes and edge sampling

The two size values are standard deviations in pixels. Greater spread suppresses broader detail.

`Filters > Blur > Gaussian Blur`

1. Link X and Y for an even blur. At final resolution start near **1–2 px** for fine texture and increase for wider transitions.
2. Unlink the chain and reduce Y toward zero to blur mainly horizontally. Reverse the values for a vertical smear.
3. Compare edge policies at the layer boundary. Clamping repeats edge pixels while transparent sampling can thin an opaque edge.

![Hard edge · Even spread · X only](./assets/diagram.svg)

4. Preview at 100%. Leave Merge Filter off for an editable effect. Blur the mask thumbnail instead to soften only coverage.
5. For contrast protection try `Filters > Blur > Selective Gaussian Blur`. Lower the maximum delta to exclude neighbors that differ strongly.
