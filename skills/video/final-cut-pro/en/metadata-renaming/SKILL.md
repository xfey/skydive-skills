---
name: final-cut-pro-metadata-renaming
title: "Metadata views and batch naming tokens"
description: "Build readable browser names from camera metadata and reusable separators."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Apply Custom Name", "metadata", "Name Presets"]
sources:
  - title: "Apple · Batch rename clips"
    url: "https://support.apple.com/guide/final-cut-pro/batch-rename-clips-ver16e105/mac"
  - title: "Apple · Modify metadata views"
    url: "https://support.apple.com/guide/final-cut-pro/modify-metadata-views-ver397297af/mac"
  - title: "Apple · Create and share column sets"
    url: "https://support.apple.com/guide/final-cut-pro/create-and-share-column-sets-verab0506275/mac"
---

# Metadata views and batch naming tokens

Naming tokens pull a different value from each selected clip. Fixed text repeats across the selection.

1. Select clips in the browser. In the Info inspector (**⌘4**) use the Metadata View menu to expose camera, scene and take fields. Populate missing values first.

2. Choose `Apply Custom Name > Edit`. Duplicate an existing naming preset with a **⌃-click** or create a new one.

![Metadata tokens in the Format field · Camera / Scene / Take / Browser name](./assets/diagram.svg)

3. Drag tokens from Clip Info, Date/Time or Camera to the Format field. Drag to reorder, type separators between tokens and use Delete to remove one.

4. Confirm and choose the preset from Apply Custom Name. Browser clip names change while the original filenames remain available for relinking.
