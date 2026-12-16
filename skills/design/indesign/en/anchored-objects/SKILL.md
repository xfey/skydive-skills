---
name: indesign-anchored-objects
title: "Inline, above-line and spine-relative anchored objects"
description: "Tie a frame to an insertion point while controlling its position relative to a line, margin or spine."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Anchored Object", "Inline", "Above Line", "Relative to Spine"]
sources:
  - title: "Create and position anchored objects"
    url: "https://helpx.adobe.com/indesign/desktop/add-graphics-and-media/transform-and-arrange-objects/create-position-anchored-objects.html"
  - title: "Transform anchored objects"
    url: "https://helpx.adobe.com/indesign/desktop/add-graphics-and-media/transform-and-arrange-objects/transform-anchored-objects.html"
  - title: "Manage and update anchored objects"
    url: "https://helpx.adobe.com/indesign/desktop/add-graphics-and-media/transform-and-arrange-objects/manage-update-anchored-objects.html"
---

# Inline, above-line and spine-relative anchored objects

The anchor marker moves with its text. Position determines whether the object occupies line space or tracks a separate reference.

1. **Insert.** Put the caret in the story and choose `Object > Anchored Object > Insert`. Set content type and dimensions. To anchor an existing object inline, cut it and paste at the caret.

2. **Inline / Above Line.** Inline sits on the baseline with a Y Offset. Above Line reserves a row above the anchor line. Set alignment and the space before and after it.

![Inline · Object advances with the text · Custom · relative to spine · Outside position mirrors across pages](./assets/anchored-objects.svg)

3. **Custom.** Select the frame, choose `Object > Anchored Object > Options` and set Position to Custom. Choose the object point, then its reference point. Set X Relative To page margin and Y Relative To line baseline. Offsets move the two points apart.

4. **Mirror.** Enable **Relative to Spine** and choose the outside reference for a margin object that switches sides on reflow. Keep within top/bottom column boundaries restricts vertical drift.
