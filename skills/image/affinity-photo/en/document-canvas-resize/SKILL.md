---
name: affinity-photo-document-canvas-resize
title: "Resize Document, Resize Canvas and resampling"
description: "Separate pixel scaling from print DPI and border changes, then choose a resampling kernel."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["DPI", "Lanczos 3", "Resample", "Resize Document", "Resize Canvas", "Resample off"]
sources:
  - title: "Affinity Photo 2 · Changing image size"
    url: "https://affinity.help/photo2/en-US.lproj/pages/SizeTransform/imageSize.html"
  - title: "Affinity Photo 2 · Changing canvas size"
    url: "https://affinity.help/photo2/en-US.lproj/pages/SizeTransform/canvasSize.html"
  - title: "Affinity Photo 2 · Keyboard shortcuts"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Workspace/shortcuts.html"
  - title: "Affinity Photo 2 · Expressions for field input"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Workspace/expressions.html"
---

# Resize Document, Resize Canvas and resampling

Separate pixel scaling from print DPI and border changes, then choose a resampling kernel.

1. Open **Document > Resize Document** with **⌘⌥I** (**Ctrl+Alt+I**). Disable **Resample** to edit print DPI without changing pixels. Print width in inches equals pixel width divided by DPI.

2. Enable **Resample** and link dimensions. Enter `50%` to halve a dimension. With dimensions unlinked, `w/2` in Height sets height to half the width.

![Resize Document, Resize Canvas and resampling · Resize Document · Resize Canvas · Resample off](./assets/controls.svg)

3. Use **Nearest Neighbor** for hard pixel steps, **Bilinear** for quick reductions and **Bicubic** for smoother enlargement. **Lanczos 3** is sharper. Non-separable is slightly slower than separable.

4. Use **Document > Resize Canvas** via **⌘⌥C** (**Ctrl+Alt+C**) to change borders without scaling artwork. **Anchor** fixes the chosen side or corner. A center anchor distributes the change equally.
