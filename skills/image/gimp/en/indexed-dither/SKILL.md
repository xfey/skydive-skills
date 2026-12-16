---
name: gimp-indexed-dither
title: "Indexed palettes and dithering"
description: "Limit a copy to a fixed palette and distribute quantization error across gradients."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Indexed", "Colormap", "Floyd–Steinberg", "GIF", "Dithering"]
sources:
  - title: "GIMP 3.0 — Indexed mode"
    url: "https://docs.gimp.org/3.0/en/gimp-image-convert-indexed.html"
  - title: "GIMP 3.0 — Colormap Dialog"
    url: "https://docs.gimp.org/3.0/en/gimp-indexed-palette-dialog.html"
  - title: "GIMP 3.0 — Export Image as GIF"
    url: "https://docs.gimp.org/3.0/en/file-gif-export.html"
---

# Indexed palettes and dithering

Indexed pixels reference a palette of at most 256 entries. Editing one entry changes every pixel using that index.

`Image > Mode > Indexed`

1. Duplicate the RGB master. Generate an optimum palette with a color limit or choose a custom palette to enforce shared colors.
2. Disable removal of unused entries when index positions must stay stable. Reserve room for transparency when targeting GIF.
3. Compare no dithering for flat artwork with Floyd–Steinberg error diffusion for gradients. Positioned dithering can reduce temporal noise across frames.

![Continuous · Palette · Error diffusion](./assets/diagram.svg)

4. Enable transparency dithering only to approximate soft edges with a binary pattern. GIF cannot store fractional alpha.
5. Inspect `Windows > Dockable Dialogs > Colormap` after conversion. Returning to RGB enables more editing tools but cannot restore discarded colors.
