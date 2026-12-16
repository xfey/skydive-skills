---
name: gimp-jpeg-quality
title: "JPEG quality, subsampling and preview"
description: "Trade file size against edge detail and color resolution in a lossy export."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["JPEG", "Opaque base", "Subsampling", "Detail preview", "Output"]
sources:
  - title: "GIMP 3.0 — Export Image as JPEG"
    url: "https://docs.gimp.org/3.0/en/file-jpeg-export.html"
  - title: "GIMP 3.0 — Reducing the File Size Even More"
    url: "https://docs.gimp.org/3.0/en/gimp-using-web-reducing-file-size.html"
---

# JPEG quality, subsampling and preview

JPEG omits transparency. An explicit opaque backing layer controls the color beneath translucent edges.

`File > Export As` · **Cmd+Shift+E** (Windows/Linux **Ctrl+Shift+E**)

1. Set final pixel dimensions, add the intended background and enter **.jpg**. Use an sRGB copy for typical web viewers.
2. Enable the image-window preview. Compare quality around **80–95** at 100% with the estimated file size.
3. Open advanced options. **4:4:4** keeps full chroma samples for sharp colored edges. **4:2:0** reduces chroma resolution for smaller files.

![Opaque base · Subsampling · Detail preview](./assets/diagram.svg)

4. Progressive encoding displays successive refinements. Optimization changes coding efficiency independently of the quality slider.
5. Include the intended profile and review EXIF, XMP and IPTC options. Return to XCF for edits to avoid repeated JPEG recompression.
