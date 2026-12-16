---
name: macos-shortcuts-combine-images
title: "Combine Images direction, grid and spacing"
description: "Arrange an ordered image list on one canvas and predict the output dimensions."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Combine Images", "Grid", "Spacing"]
sources:
  - title: "Transform actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/transform-actions-apd1d9413cfb/7.0/mac/26"
  - title: "Use list actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-list-actions-apd4dcacc115/7.0/mac/26"
  - title: "Run shortcuts from the command line · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/run-shortcuts-from-the-command-line-apd455c82f02/7.0/mac/26"
---

# Combine Images direction, grid and spacing

Arrange an ordered image list on one canvas and predict the output dimensions.

1. Search for **Combine Images** and bind the entire list. To control sequence, put individual image tokens on separate rows of **List**.

2. Choose **Horizontally** for one row or **Vertically** for one column. Normalize heights for a row and widths for a column with **Resize Image**.

3. Choose **In a Grid** for a tiled layout. Crop to a common aspect ratio first to keep cell shapes consistent.

![Horizontally — A   B   C · Vertically — 3 rows · In a Grid — 2 × 2 for 4](./assets/diagram.svg)

4. Expand the card and set **Spacing** in pixels. Three 400-pixel-wide images with 10-pixel gaps occupy 1220 pixels in one row.

5. After a resizing loop choose **Repeat Results** as input to a single combine action. Putting the join inside the loop supplies only the current item per pass.
