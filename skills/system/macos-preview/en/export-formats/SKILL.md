---
name: macos-preview-export-formats
title: "Extended export formats and TIFF compression"
description: "Reveal older formats and choose quality, transparency or lossless compression."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Format", "OpenEXR", "TIFF", "Compression"]
sources:
  - title: "Convert image file types · Apple Support"
    url: "https://support.apple.com/guide/preview/convert-image-file-types-prvw1012/mac"
  - title: "Export PDFs and images · Apple Support"
    url: "https://support.apple.com/guide/preview/export-pdfs-and-images-prvw0e8da223/mac"
---

# Extended export formats and TIFF compression

Reveal older formats and choose quality, transparency or lossless compression.

1. `File > Export` opens **Format**. Common choices include HEIC, JPEG, JPEG-2000, PDF, PNG and TIFF. OpenEXR may already appear in the standard list.

2. Hold `⌥` **before clicking** the Format menu to reveal additional encoders. Look here for ICNS, Photoshop (PSD), SGI or TGA on versions that offer them.

3. The choices depend on macOS and the source image. Being able to read a format does not guarantee an export option or preservation of Photoshop layers.

![Format · ⌥ + click  /  JPEG · Quality  /  TIFF · LZW](./assets/diagram.svg)

4. JPEG and JPEG-2000 expose **Quality**. Lowering it usually reduces file size. For transparent cutouts choose PNG and keep **Alpha** enabled where shown.

5. For TIFF open **Compression** if offered. **None** stores uncompressed image data. LZW or ZIP, when listed, compress losslessly and often help with flat colors.

6. Save to a new filename. Reopening and repeatedly exporting a lossy JPEG can compound artifacts even at the same quality setting.
