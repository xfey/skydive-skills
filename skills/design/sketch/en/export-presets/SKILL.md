---
name: sketch-export-presets
title: "Export presets, scales and filenames"
description: "Combine density and target-size exports with prefixes, suffixes and reusable preset sets."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Make Exportable", "PNG", "JPG", "WebP", "SVG", "PDF"]
sources:
  - title: "Importing & exporting"
    url: "https://www.sketch.com/docs/designing/importing-and-exporting/"
  - title: "Presets"
    url: "https://www.sketch.com/docs/interface-and-settings/mac-app-settings/presets/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# Export presets, scales and filenames

Select a layer or frame and click **Inspector → Make Exportable** (⌘E). Start from **Preset Sets** or click **+** to add rows. Each row generates a file.

- In **Size**, a 48 × 24 layer yields 48 × 24 at **1x**, 96 × 48 at **2x** and 144 × 72 at **3x**. The default is 1x PNG.

- Type **128w** for 128 × 64 or **128h** for 256 × 128 at that aspect ratio. Use **Prefix/Suffix** and enter distinct names such as suffix **@2x**.

![One 48 by 24 layer exported at three densities and one fixed width](./assets/export-presets.svg)

- **Format** offers PNG for transparency, JPG or WebP with quality controls, and SVG or PDF for vector output. Check Size after switching to vector because it can reset to 1x.

- Use **Sketch → Settings → Export Presets** to add and name reusable sets. The radio button chooses the default. Removing a row in one layer’s Inspector edits that layer’s outputs.

- Click **Export Selected** for this selection. **File → Export → All Assets** (⇧⌘E) opens a batch picker for marked assets. For ordered pages use **File → Export → Export Frames to PDF**.
