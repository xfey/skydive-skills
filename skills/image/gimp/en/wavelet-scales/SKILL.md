---
name: gimp-wavelet-scales
title: "Wavelet decomposition scales and residual"
description: "Separate fine texture, larger structures and overall color for selective retouching."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Wavelet-decompose", "Frequency separation", "Residual", "Grain merge", "Filters"]
sources:
  - title: "GIMP 3.0 — Wavelet Decompose"
    url: "https://docs.gimp.org/3.0/en/plug-in-wavelet-decompose.html"
  - title: "GIMP 3.0 — Layer Groups"
    url: "https://docs.gimp.org/3.0/en/gimp-layer-groups.html"
---

# Wavelet decomposition scales and residual

Wavelet decomposition builds a reconstructing layer stack. The first scale contains the finest detail and the residual carries broad tones.

`Filters > Enhance > Wavelet-decompose`

1. Choose a scale count suited to the pixel dimensions. More scales isolate progressively coarser structures and use more memory.
2. Enable creation of a layer group and optional masks for each detail layer. Keep the generated order and blend modes.
3. Toggle one scale at a time while viewing the composite. Identify which band contains the unwanted texture.

![Fine detail · Scale layers · Residual](./assets/diagram.svg)

4. Paint black on that scale’s mask for local suppression. Lower its opacity for a global reduction without editing the residual.
5. Modify the residual for broad color changes. Compare the whole group against the original and save XCF to retain the decomposition.
