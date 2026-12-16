---
name: blender-uv-udim-tiles
title: "UDIM tile numbering, UV offsets and file tokens"
description: "Move islands by whole tiles and map one image data-block to numbered texture files."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["UDIM", "UV Editor", "Tiled", "Image Texture"]
sources:
  - title: "Blender 4.5 · UDIMs"
    url: "https://docs.blender.org/manual/en/4.5/modeling/meshes/uv/workflows/udims.html"
  - title: "Blender 4.5 · Image Settings"
    url: "https://docs.blender.org/manual/en/4.5/editors/image/image_settings.html"
---

# UDIM tile numbering, UV offsets and file tokens

UDIM numbers run across ten columns per row. For zero-based column u and row v use `1001 + u + 10v`.

- In the Image Editor choose **Image → New → Tiled**. Set tile dimensions and create the base image at **1001**.

- Open **N → Image → UDIM Tiles → +**. Set the first number and count. Enable **Fill** or use **Fill Tile** before saving, since empty tiles have no pixels to write.

- Select mesh faces in Edit Mode. In the UV Editor select a complete island and use **G X 1** for the next column or **G Y 1** for the next row. From 1001 these reach 1002 and 1011.

![Moving from tile 1001](./assets/controls.svg)

- Use the tiled image in **Shader Editor → Image Texture** with the matching **UV Map**. A fractional wrap before the Vector input would collapse coordinates back to tile 1001.

- Use **Image → Save As** with `color.<UDIM>.png`. The alternative `<UVTILE>` uses one-based labels, so tile 1011 maps to `u1_v2`.
