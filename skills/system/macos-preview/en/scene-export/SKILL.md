---
name: macos-preview-scene-export
title: "USDZ packaging and camera exports"
description: "Choose a scene package, image sequence, movie or spatial photo in macOS 27."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS 27"
category: system
lang: en
os: [macos]
tags: ["Compress Textures", "Export Frame Sequence", "QuickTime Movie"]
sources:
  - title: "Export a 3D file · Apple Support"
    url: "https://support.apple.com/guide/preview/export-a-3d-file-prvw1gxwpz8/mac"
  - title: "View 3D files · Apple Support"
    url: "https://support.apple.com/guide/preview/view-3d-files-prvw11474/mac"
---

# USDZ packaging and camera exports

Choose a scene package, image sequence, movie or spatial photo in macOS 27.

1. `File > Export > Format` → **USDZ** bundles the scene and assets. Enable **Compress Textures** or **Compress Geometry** independently to reduce package size.

2. Choose **USDA** for text or **USDC** for binary. Exporting a USDZ as USD produces a folder containing the scene and external assets such as textures.

3. Before rendering, choose `View > Cameras` and select the desired camera. Preview exports the current camera view. With **Raytracer**, choose a **Quality** preset.

![USDZ · Package  /  Images · Frames  /  Movie · Range](./assets/diagram.svg)

4. For stills choose `File > Export` → **Image**. Enable **Export Frame Sequence** and enter **Start Frame** and **End Frame** for separate frame files.

5. Only animated sources offer **QuickTime Movie**. Select **Custom Frame Range** to limit the movie to part of the timeline.

6. For a spatial photo choose `Markup > Camera` and add a **Standard** or **Immersive** camera at the current view. Select it in the sidebar and export as HEIC.
