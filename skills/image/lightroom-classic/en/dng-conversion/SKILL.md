---
name: lightroom-classic-dng-conversion
title: "Convert Photos to DNG and Render to DNG"
description: "DNG conversion can retain raw sensor data, while Render to DNG fixes the current appearance in a new file."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Convert Photos to DNG", "Render to DNG", "Raw", "Compatibility"]
sources:
  - title: "How to manage photos within folders in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/manage-catalogs-and-files/photos.html"
  - title: "How to specify import options in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/import-photos/photo-video-import-options.html"
  - title: "How to export Lightroom Classic files to disk or CD"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/export-photos/export-files-disk-or-cd.html"
---

# Convert Photos to DNG and Render to DNG

**Library > Convert Photos to DNG** acts on a Grid selection (**G**). In Loupe, Compare or Survey only the active image converts even with multiple Filmstrip selections.

1. Enable **Only Convert Raw Files**. Choose **Compatibility** for the oldest receiving Camera Raw version. Leave lossy compression off when retaining full raw data.
2. **Embed Original Raw File** stores the proprietary source inside the DNG and increases its size. **JPEG Preview** controls the embedded display image separately.

![Original raw · Convert · raw data · Render · pixels](./assets/controls.svg)

3. Conversion replaces the source entry in this catalog. Leave **Delete Originals After Successful Conversion** unchecked to keep the source file on disk.
4. To freeze the current look, right-click in Develop and choose **Render to DNG**. The new Filmstrip item contains rendered TIFF data, including masks and lens blur. Return to the source to change those settings.
