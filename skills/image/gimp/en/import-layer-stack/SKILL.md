---
name: gimp-import-layer-stack
title: "Import files into an existing layer stack"
description: "Bring multiple files into one image and reconcile unequal layer extents."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Open as Layers", "Source files", "Layer order", "Canvas bounds", "Layers"]
sources:
  - title: "GIMP 3.0 — Open as Layers…"
    url: "https://docs.gimp.org/3.0/en/gimp-file-open-as-layer.html"
  - title: "GIMP 3.0 — Fit Canvas to Layers"
    url: "https://docs.gimp.org/3.0/en/gimp-image-resize-to-layers.html"
  - title: "GIMP 3.0 — Move"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-move.html"
---

# Import files into an existing layer stack

Open as Layers uses the active image as the destination. Its canvas dimensions remain the initial output boundary.

`File > Open as Layers` · **Cmd+Option+O** (Windows/Linux **Ctrl+Alt+O**)

1. Activate the destination tab first. Select a range of files with **Shift** or toggle individual files with **Cmd** (Windows/Linux **Ctrl**).
2. After import inspect the order in Layers. Drag rows into the desired sequence and rename them before using the stack for animation or compositing.
3. Enable `View > Show All` to see portions that extend past the existing canvas. Use `Image > Fit Canvas to Layers` to include their full dimensions.

![Source files · Layer order · Canvas bounds](./assets/diagram.svg)

4. For precise alignment press **M** and move the selected layers. Reduce upper-layer opacity temporarily to compare corresponding edges.
5. Keep the layered assembly as XCF. Imported pixels are embedded copies, so later source-file edits require a new import.
