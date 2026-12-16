---
name: capture-one-photoshop-roundtrip
title: "Photoshop round trips with Edit With and Open With"
description: "Edit With renders the adjusted variant and registers the derivative. Open With passes the existing file to an application."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Edit With", "Open With", "Photoshop", "PSD", "TIFF"]
sources:
  - title: "Making image adjustments with an external editor"
    url: "https://support.captureone.com/hc/en-us/articles/360002638238-Making-image-adjustments-with-an-external-editor"
  - title: "Opening images in an external editor"
    url: "https://support.captureone.com/hc/en-us/articles/360002627737-Opening-images-in-an-external-editor"
  - title: "Modifying file settings when exporting images"
    url: "https://support.captureone.com/hc/en-us/articles/360002629917-Modifying-file-settings-when-exporting-images"
  - title: "Adjustments tool"
    url: "https://support.captureone.com/hc/en-us/articles/360020904857-Adjustments-tool"
---

# Photoshop round trips with Edit With and Open With

Edit With renders the adjusted variant and registers the derivative. Open With passes the existing file to an application.

1. Select the RAW and choose **Image > Edit With > Adobe Photoshop**. Use 16-bit TIFF or PSD with an embedded RGB profile for further tonal work.

2. Set scale and crop handling. Use **Respect Crop** to bake in framing or **Ignore Crop** for the full canvas. For PSD, **Crop to Path** carries a path.

![RAW (Current adjustments) · Edit With (16-bit TIFF or PSD) · Open With (Reopen saved layers)](./assets/controls.svg)

3. Edit in Photoshop and save to the same file. Enable **Maximize Compatibility** for layered PSDs so Capture One can read the composite. The original RAW remains independent.

4. To revise layers choose **Image > Open With** on that PSD. Using Edit With again re-renders a flattened copy. A recipe’s **Open With** field launches Photoshop after export.
