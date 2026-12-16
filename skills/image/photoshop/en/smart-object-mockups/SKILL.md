---
name: photoshop-smart-object-mockups
title: "Smart Objects for reusable mockups, shared copies and warp"
description: "Control which instances update together and preserve Distort or Cylinder transforms when replacing content."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Smart Objects, mockup, Distort, Cylinder, packaging]
sources:
  - title: "Edit Smart Object contents in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-manage-layers/smart-objects/edit-the-contents-of-a-smart-object.html"
  - title: "Duplicate Smart Objects in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/create-manage-layers/smart-objects/duplicate-an-embedded-smart-object.html"
  - title: "Warp layers with cylindrical transform in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/effects-filters/artistic-stylize-filters/warp-a-layer-wth-cylindrical-transform.html"
  - title: "食品包装，用PS制作一个简单的食品包装样机 - 广告包装 - PS教程自学网"
    url: "https://www.16xx8.com/photoshop/jiaocheng/2017/145557.html"
---

# Smart Objects for reusable mockups, shared copies and warp

A Smart Object separates its source pixels from the parent layer’s transforms, mask and filters. Keep the source canvas dimensions constant for precise replacements.

1. Choose `File > Place Embedded` for a self-contained source or `File > Place Linked` for an external file. For a flat plane press **Cmd+T** (Windows **Ctrl+T**) and right-click **Distort** to move the four corners independently.
2. For curved surfaces choose `Edit > Transform > Warp` and **Cylinder**. The upper middle control adjusts both arcs, the lower one adjusts the bottom arc alone. Move the center sideways to shift perspective.
3. Put masks and lighting adjustments in the parent document to keep them independent of source edits.

![Flat insert · Master PSD, Distort, Cylinder](./assets/diagram.svg)

4. For embedded objects, **Cmd+J** (Windows **Ctrl+J**) creates another instance of the same source. `Layer > Smart Objects > New Smart Object via Copy` creates an independent source.
5. Double-click the thumbnail, edit and press **Cmd+S** (Windows **Ctrl+S**) to update all shared instances. Use `Layer > Smart Objects > Replace Contents` to substitute another file directly.

![Edit propagation · Duplicate layer, Via Copy, Outer mask](./assets/settings.svg)
