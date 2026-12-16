---
name: photoshop-generator-image-assets
title: "Generator Image Assets naming and export syntax"
description: "Encode scale, transparency and JPEG quality in layer names to rebuild web assets as a PSD changes."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Generator, Image Assets, PNG32, JPEG, slicing]
sources:
  - title: "Generate image assets from layers in Photoshop on desktop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/save-and-export/export-files-to-different-formats/generate-image-assets-from-layers.html"
  - title: "Image asset generator naming syntax in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/automate-tasks/automation-settings-and-presets/image-asset-generator-naming-syntax.html"
---

# Generator Image Assets naming and export syntax

Generator uses the bounds of the named layer or group. Separate multiple outputs with commas. Each output can specify its own size, subfolder, filename and format.

1. Save a local PSD. Group layers with **Cmd+G** (Windows **Ctrl+G**). Double-click the group name and enter `icon@2x.png32, 50% icon.png32`. The `.png32` suffix preserves full alpha transparency.
2. Choose `File > Automate > Generator Plugins > Image Assets`. If the submenu is hidden, check **Enable Generator** in **Preferences > Plug-Ins**.
3. For JPEG, use `hero.jpg8, 50% small/hero.jpg8`. A space separates the scale from the path. The slash creates a subfolder and **8** requests **80%** quality.

![Group bounds · Icon group, 128 px, 64 px](./assets/diagram.svg)

4. Press **Cmd+S** (Windows **Ctrl+S**) and inspect the sibling `-assets` folder. The suffix `@2x` is literal. Only `50%` scales the output, halving both dimensions.
5. Name an empty layer `default 200%` to set a document-wide scale. Explicit size prefixes override it. Toggle **Image Assets** off to pause updates and retain existing files.

![Generator syntax · .png32, .jpg8, 50%](./assets/settings.svg)
