---
name: gimp-webp-quality
title: "WebP lossless mode and alpha quality"
description: "Control color and transparency compression independently in still WebP output."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["WebP", "Image detail", "Alpha edge", "Quality controls", "Output"]
sources:
  - title: "GIMP 3.0 — Export Image as WebP"
    url: "https://docs.gimp.org/3.0/en/file-webp-export.html"
  - title: "GIMP 3.0 — Export As…"
    url: "https://docs.gimp.org/3.0/en/gimp-file-export-as.html"
---

# WebP lossless mode and alpha quality

Lossless mode preserves encoded pixel values. Lossy mode offers separate image and alpha quality settings.

`File > Export As` · **Cmd+Shift+E** (Windows/Linux **Ctrl+Shift+E**)

1. Enter **.webp** and leave animation off for a still composite. Choose a source type matching photographic or drawn content.
2. Enable lossless for sharp repeated graphics. The quality controls become unavailable when lossless encoding determines fidelity.
3. For lossy output adjust image quality first. Compare detailed areas with smooth gradients at final size.

![Image detail · Alpha edge · Quality controls](./assets/diagram.svg)

4. Raise alpha quality independently when translucent boundaries show steps. Test over contrasting backdrops to reveal edge artifacts.
5. Include the intended color profile and compare actual exported sizes. Keep XCF for a version with layers and editable effects.
