---
name: lightroom-classic-web-gallery
title: "Web gallery metadata, templates and local export"
description: "Web generates a linked HTML gallery from a collection, with reusable styling and dynamic captions."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Web", "Gallery", "Image Info", "HTML"]
sources:
  - title: "Creating web galleries in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/web-galleries/creating-web-galleries-basic-workflow.html"
  - title: "Work with web gallery layouts in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/web-galleries/web-gallery-layouts.html"
  - title: "Work with web gallery templates and settings in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/web-galleries/web-gallery-templates-settings.html"
  - title: "Preview, export, and upload web photo galleries in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/web-galleries/preview-export-upload-web-photo.html"
---

# Web gallery metadata, templates and local export

**Web > Layout Style** sets the gallery engine. Start with an ordered regular collection. Choose an HTML layout and a matching preset in **Template Browser**.

1. Enter the gallery and collection titles in **Site Info**. Set the background and text contrast in **Color Palette** and configure thumbnails in **Appearance**.
2. Enable **Image Info > Caption > Edit** and insert a metadata token. Photos without that value leave a gap. Set JPEG quality and watermark under **Output Settings**.

![Gallery folder · index.html · Images + styles](./assets/controls.svg)

3. Click **Preview in Browser** to follow thumbnail and full-size links. Save the design with **Template Browser > +**. A saved Web gallery also retains the selected photos.
4. Click **Export** and choose a local folder. Keep the generated HTML, images and support folders together so relative paths still work when the gallery moves.
