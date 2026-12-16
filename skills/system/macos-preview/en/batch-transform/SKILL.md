---
name: macos-preview-batch-transform
title: "Batch resize, rotate and flip"
description: "Target a group of image files from one thumbnail sidebar."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Open groups of files in the same window", "Adjust Size", "Flip Horizontal"]
sources:
  - title: "Change Preview settings · Apple Support"
    url: "https://support.apple.com/guide/preview/change-preview-settings-prvw5518ecc0/mac"
  - title: "Crop, resize, or rotate an image · Apple Support"
    url: "https://support.apple.com/guide/preview/crop-resize-or-rotate-an-image-prvw2015/mac"
  - title: "Keyboard shortcuts · Apple Support"
    url: "https://support.apple.com/guide/preview/keyboard-shortcuts-cpprvw0003/mac"
---

# Batch resize, rotate and flip

Target a group of image files from one thumbnail sidebar.

1. `Preview > Settings > Images` → **Open groups of files in the same window** groups files opened together. Select the images in Finder and open them in one operation.

2. Choose `View > Thumbnails`. Click a thumbnail before `⌘A` so the command selects files. `⌘`-click to exclude individual images.

3. Choose `Tools > Adjust Size`. For mixed dimensions use **percent** with **Scale proportionally**. Enter 50% to halve each width and height. Enable **Resample image** for fewer pixels.

![Sidebar · ⌘A  /  Resize · 50%  /  Rotate · ⌘R](./assets/diagram.svg)

4. Use **Fit into** for a shared bounding box. The linked dimensions can differ between portrait and landscape images.

5. With the group selected, `⌘L` or `⌘R` rotates every selected file. `Tools > Flip Horizontal` mirrors left to right and **Flip Vertical** swaps top and bottom.

6. These edits can autosave to the originals. Work on copies to retain full resolution. For viewing only, `⌥⌘9` fits all images without rewriting pixels.
