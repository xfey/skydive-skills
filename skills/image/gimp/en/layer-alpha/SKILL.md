---
name: gimp-layer-alpha
title: "Alpha channel, lock and selection"
description: "Erase to transparency, preserve coverage when recoloring and load an existing silhouette."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Add Alpha Channel", "Lock alpha channel", "Alpha to Selection", "Transparency", "Layers"]
sources:
  - title: "GIMP 3.0 — Add Alpha Channel"
    url: "https://docs.gimp.org/3.0/en/gimp-layer-alpha-add.html"
  - title: "GIMP 3.0 — Alpha to Selection"
    url: "https://docs.gimp.org/3.0/en/gimp-layer-alpha-selection-replace.html"
---

# Alpha channel, lock and selection

Alpha belongs to individual pixels. Layer opacity scales the entire layer during compositing.

`Layer > Transparency > Add Alpha Channel`

1. If the command is disabled on a single ordinary layer, check whether alpha already exists in Channels.
2. Clear a selection with `Edit > Clear`. With alpha available and unlocked the checkerboard can show through where no lower layer covers it.
3. Choose `Layer > Transparency > Alpha to Selection` to load opaque areas and partially transparent edges.

![Opaque · Transparency · Alpha selection](./assets/diagram.svg)

4. For recoloring, clear the selection and enable **Lock alpha channel** in the lock column. Painting updates color while preserving existing coverage.
5. Unlock alpha before erasing. Removing the alpha channel fills transparent areas using the background color.
