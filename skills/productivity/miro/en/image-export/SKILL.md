---
name: miro-image-export
title: "Image export areas, high-resolution JPG and SVG"
description: "Control the crop separately from output resolution and avoid enlarging compressed bitmap sources."
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["High resolution", "Crop region", "JPG pixels", "SVG paths"]
sources:
  - title: "How to export your board"
    url: "https://help.miro.com/hc/en-us/articles/360017572754-How-to-export-your-board"
  - title: "Toolbars"
    url: "https://help.miro.com/hc/en-us/articles/360017730553-Toolbars"
  - title: "How to allow or restrict copying and exporting boards and content"
    url: "https://help.miro.com/hc/en-us/articles/360018350399-How-to-allow-or-restrict-copying-and-exporting-boards-and-content"
---

# Image export areas, high-resolution JPG and SVG

Control the crop separately from output resolution and avoid enlarging compressed bitmap sources.

1. Open `Main menu → Board → Export → Save as image`. Adjust the selection rectangle around the desired area. Trim unused canvas so the subject fills the output.

2. For repeatable boundaries select a frame → `… → Export as image`. To capture a whole selection first use `… → Create frame` and export that frame.

3. For JPG choose `Small`, `Medium` or `Large` where available. Larger presets provide more raster detail for the same crop. Free teams are limited to low resolution.

![Crop region · JPG pixels · SVG paths](./assets/diagram.svg)

4. Choose `Vector` for SVG or PDF output when available. Native paths and text scale cleanly. An uploaded screenshot remains a bitmap and cannot gain detail from the wrapper.

5. Click `Export` and look in browser downloads. If the export action is unavailable, owners can inspect `Share → Sharing settings → Who can copy board content` for restrictions.
