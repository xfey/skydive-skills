---
name: pixelmator-pro-clipping-sets
title: "Clipping sets and base-layer boundaries"
description: "Confine artwork to live text or shapes while positioning the two layers independently."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Clipping Mask", "base layer", "Arrange"]
sources:
  - title: "Make a clipping mask in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix8c3811aa7/mac"
  - title: "Keyboard shortcuts and gestures in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix71a3304c4/mac"
---

# Clipping sets and base-layer boundaries

1. In **Layers**, place the intended base directly below the content. Use `⌘[` or `⌘]` to move the selected layer back or forward one position.

2. Control-click the upper layer and choose **Create Clipping Mask** (⌥⌘G). Alternatively, ⌥-click the dividing line between the two rows.

3. The bottom layer supplies the silhouette. Transparent holes in letters remain open. A fully opaque rectangular base clips only at its outer edges.

![Upper image / Base silhouette / Clipped result](./assets/diagram.svg)

4. Select the upper row and drag with **Arrange** (`V`) to change the crop. Moving it far enough to uncover part of the base exposes the base artwork.

5. Edit the lower text or shape to change the aperture. To translate the entire composition together, select both rows before moving.

6. Control-click the clipped layer and choose **Release Clipping Mask**. The upper content reappears beyond the boundary at its current position.
