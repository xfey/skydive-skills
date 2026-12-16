---
name: gimp-png-alpha
title: "PNG alpha, bit depth and compression"
description: "Export transparent edges without confusing compression level with color precision."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["PNG", "Alpha", "RGB channels", "Bit depth", "Output"]
sources:
  - title: "GIMP 3.0 — Export Image as PNG"
    url: "https://docs.gimp.org/3.0/en/file-png-export.html"
  - title: "GIMP 3.0 — Add Alpha Channel"
    url: "https://docs.gimp.org/3.0/en/gimp-layer-alpha-add.html"
---

# PNG alpha, bit depth and compression

PNG compression is lossless. Pixel format and color conversion can still change the result.

`File > Export As` · **Cmd+Shift+E** (Windows/Linux **Ctrl+Shift+E**)

1. Hide any opaque background. Check the composite over the checkerboard and enter a **.png** filename.
2. Choose RGB with alpha for partial transparency. Use 16 bits per channel for high-precision gradients when the receiving application supports it.
3. Increase compression for smaller files at the expense of encoding time. Changing this setting alone leaves decoded pixels identical.

![Alpha · RGB channels · Bit depth](./assets/diagram.svg)

4. Preserving color values of fully transparent pixels can matter to downstream texture processing. Check availability for the current layer configuration.
5. Include the intended ICC profile and review metadata switches. Reopen over dark and light backgrounds to distinguish a matte fringe from missing alpha.
