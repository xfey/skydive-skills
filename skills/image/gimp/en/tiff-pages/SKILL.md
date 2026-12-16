---
name: gimp-tiff-pages
title: "TIFF pages, compression and CMYK output"
description: "Choose a merged raster or multipage TIFF and select a print profile."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["TIFF", "Layer stack", "TIFF pages", "CMYK profile", "Output"]
sources:
  - title: "GIMP 3.0 — Export Image as TIFF"
    url: "https://docs.gimp.org/3.0/en/file-tiff-export.html"
  - title: "GIMP 3.0 — Soft-Proof Profile"
    url: "https://docs.gimp.org/3.0/en/gimp-image-soft-proof-profile-assign.html"
---

# TIFF pages, compression and CMYK output

Saving layers writes separate TIFF pages, starting with the bottom layer. Readers that show only page one may display just the background.

`File > Export As` · **Cmd+Shift+E** (Windows/Linux **Ctrl+Shift+E**)

1. Set precision and print resolution before entering **.tif**. Disable **Save Layers** for a single rendered composite.
2. For multiple pages enable layer saving. Review page order and layer bounds because some applications ignore offsets.
3. Choose LZW or Deflate for lossless compression. Avoid JPEG compression for an intermediate that will be edited again.

![Layer stack · TIFF pages · CMYK profile](./assets/diagram.svg)

4. For CMYK set `Image > Color Management > Soft-Proof Profile` to the required press ICC profile first. Enable **Export as CMYK** and confirm profile inclusion.
5. Inspect page count, color space and dimensions in the receiving application. Keep XCF for masks, effects and editable type.
