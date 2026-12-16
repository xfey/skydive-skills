---
name: gimp-visible-composite
title: "Visible snapshots, merging and flattening"
description: "Choose between a rendered copy, a partial merge and an opaque background."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["New from Visible", "Merge Visible Layers", "Flatten Image", "Transparency", "Layers"]
sources:
  - title: "GIMP 3.0 — New from Visible"
    url: "https://docs.gimp.org/3.0/en/gimp-layer-new-from-visible.html"
  - title: "GIMP 3.0 — Merge Visible Layers"
    url: "https://docs.gimp.org/3.0/en/gimp-image-merge-layers.html"
  - title: "GIMP 3.0 — Flatten Image"
    url: "https://docs.gimp.org/3.0/en/gimp-image-flatten.html"
---

# Visible snapshots, merging and flattening

Visibility determines the input composite. The command determines which source layers survive.

`Layer > New from Visible`

1. Set the eye icons first. This command creates a rendered layer above the sources while preserving the originals.
2. Hide the snapshot to resume editing underneath. Regenerate it after source changes because it has no live link.
3. Use `Image > Merge Visible Layers` to replace the visible stack. Choose expansion to retain off-canvas bounds or clipping to image size.

![Visible rows · Snapshot · Flatten](./assets/diagram.svg)

4. Leave the option to discard invisible layers off if hidden alternatives must survive. Check transparent areas with the background hidden.
5. `Image > Flatten Image` discards hidden layers and removes transparency. Work on a duplicate for an opaque handoff.
