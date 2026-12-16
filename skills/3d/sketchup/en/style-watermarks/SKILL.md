---
name: sketchup-style-watermarks
title: "Watermark placement and style updates"
description: "Layer a graphic behind or over the model and decide which scenes share the edited style."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Watermarks", "Overlay", "Update Style", "Style Warning"]
sources:
  - title: "SketchUp · Watermarking a Model"
    url: "https://help.sketchup.com/en/sketchup/watermarking-model"
  - title: "SketchUp · Creating and Editing a Style"
    url: "https://help.sketchup.com/en/sketchup/creating-and-editing-style"
  - title: "SketchUp · Creating Scenes"
    url: "https://help.sketchup.com/en/sketchup/creating-scenes"
---

# Watermark placement and style updates

**Styles → Edit → Watermark Settings** → **Add Watermark** loads an image. Enable **Display Watermarks** and name the entry to distinguish multiple layers.

- Choose **Background** behind geometry or **Overlay** in front. **Create Mask** makes white transparent and uses the background color for black areas. **Blend** controls visibility.

- **Stretched** fits the frame, **Tiled** repeats the image and **Positioned** anchors a single image. Click **Finish**. Change viewport aspect ratio to see how the anchor behaves.

![Background  ·  behind geometry · Overlay  ·  in front](./assets/controls.svg)

- **Update Style with Changes** overwrites the in-model style used by every scene referencing it. **Create New Style** preserves the old version and stores a variant.

- If a **Style Warning** appears while adding or updating a scene, choose a new style for independent settings, update the selected style for a shared change or discard unsaved style edits.

- Enable **Style and Fog** on a scene that should recall the watermark. Changing the camera alone leaves the watermark anchored to the screen.
