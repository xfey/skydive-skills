---
name: powerpoint-picture-compression
title: "Compress Pictures, effective resolution and crop data"
description: "Match stored pixel density to displayed size and choose whether to retain hidden crop regions."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Compress Pictures, Resolution, PPI, Delete cropped areas]
sources:
  - title: "Reduce the file size of your PowerPoint presentations | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/reduce-the-file-size-of-your-powerpoint-presentations"
  - title: "Crop a picture in Office | Microsoft Support"
    url: "https://support.microsoft.com/en-us/office/graphics-visuals/crop-a-picture-in-office"
  - title: "Compress Pictures in PowerPoint 2016 for Windows | Indezine"
    url: "https://www.indezine.com/products/powerpoint/learn/picturesandvisuals/2016/compress-pictures.html"
---

# Compress Pictures, effective resolution and crop data

Select a bitmap and open `Picture Format > Compress Pictures`. On Mac `File > Compress Pictures` or **Reduce File Size** in older builds can target the whole file.

1. On Mac set **Apply to** to selected or all pictures. On Windows clear **Apply only to this picture** for the entire presentation. Resolution presets vary by version.

2. Effective PPI = visible source pixels ÷ placed width in inches. At 6 inches, 150 ppi needs 900 pixels across. Selecting a higher target cannot restore missing source pixels.

![Source (1800 px) · Compress Pictures (900 px) · Crop data (Deleted)](./assets/picture-compression.svg)

3. **Delete cropped areas of pictures** discards off-frame data. Leave it off for later reframing. Saving over the original can make downsampling and crop deletion permanent.

4. On Windows `File > Options > Advanced > Image Size and Quality` controls default resolution and **Do not compress images in file**. This preference affects future handling of that file.
