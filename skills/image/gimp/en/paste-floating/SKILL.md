---
name: gimp-paste-floating
title: "Paste in place and floating data"
description: "Keep copied coordinates, collapse clipboard layers or anchor pixels into a mask."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Paste", "Paste In Place", "Floating selection", "Anchor", "Layers"]
sources:
  - title: "GIMP 3.0 — Paste"
    url: "https://docs.gimp.org/3.0/en/gimp-edit-paste.html"
  - title: "GIMP 3.0 — Paste as"
    url: "https://docs.gimp.org/3.0/en/gimp-edit-paste-as.html"
  - title: "GIMP - GIMP 3.0 Release Notes"
    url: "https://www.gimp.org/release-notes/gimp-3.0.html"
---

# Paste in place and floating data

Ordinary paste creates new layer content in 3.0. In 2.10 it normally created a floating selection.

`Edit > Paste` · **Cmd+V** (Windows/Linux **Ctrl+V**)

1. Use `Edit > Copy Visible` first to sample the rendered composite. Ordinary Copy uses selected content.
2. Choose `Edit > Paste In Place` to retain source coordinates. The regular paste position depends on the target view and selection.
3. Use `Edit > Paste as > Paste as Single Layer` when several copied layers should arrive combined.

![Clipboard · New layer · Anchor](./assets/diagram.svg)

4. To insert grayscale data into an existing mask, select the mask thumbnail and choose `Edit > Paste as > Paste as Floating Data`.
5. Position the floating data, then use `Layer > Anchor Floating Layer or Mask` to merge it into the target. Promote it to a layer instead to move it independently.
