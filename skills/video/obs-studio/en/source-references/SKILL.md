---
name: obs-studio-source-references
title: "Shared sources and independent duplicates"
description: "Separate scene-item transforms from source properties when copying inputs between scenes."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Paste (Reference)", "Paste (Duplicate)", "Filters"]
sources:
  - title: "Sources Guide"
    url: "https://obsproject.com/kb/sources-guide"
  - title: "Keyboard Shortcuts"
    url: "https://obsproject.com/kb/keyboard-shortcuts"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
---

# Shared sources and independent duplicates

A row in `Sources` places an input in a scene. Several rows can point to one input even when their sizes differ.

1. Select the original row and press **⌘C** (**Ctrl+C** on Windows/Linux). In the destination right-click the list and choose `Paste (Reference)`.

2. The reference shares `Properties` and `Filters`. A changed URL, device selection or source filter affects every reference. Use this to reuse an already open camera.

3. Resize, crop, reorder or toggle the eye on the new row independently. Hiding one reference can leave another visible and the input active.

![Two references share one filter chain while duplicates have separate settings](./assets/diagram.svg)

4. Choose `Paste (Duplicate)` for a separate source with initially copied settings. The option depends on source support. A file path can still point to the same media.

5. To transfer only an effect chain, use `Copy Filters` on the original and `Paste Filters` on a different source. Subsequent parameter edits stay independent.
