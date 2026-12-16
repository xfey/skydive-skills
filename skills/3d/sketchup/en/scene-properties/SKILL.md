---
name: sketchup-scene-properties
title: "Scene properties and selective updates"
description: "Recall a precise camera or change only visibility without disturbing the current view."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Scenes", "Properties to Save", "Update Scene", "Visible Tags"]
sources:
  - title: "SketchUp · Creating Scenes"
    url: "https://help.sketchup.com/en/sketchup/creating-scenes"
  - title: "SketchUp · Creating and Editing a Style"
    url: "https://help.sketchup.com/en/sketchup/creating-and-editing-style"
  - title: "SketchUp · Animating Scenes"
    url: "https://help.sketchup.com/en/sketchup/animating-scenes"
---

# Scene properties and selective updates

**Window → Scenes** (Windows **Window → Default Tray → Scenes**) → **Add Scene** saves the current view. Expand **Show Details** to name the scene and set **Properties to Save**.

- **Camera Location** includes orientation, zoom and field of view. Clear it for a visibility-only scene that leaves the current camera alone when recalled.

- **Visible Tags** records tag switches. **Hidden Geometry** and **Hidden Objects** record explicit hiding. An object can remain invisible through either route.

![Camera saved  ·  fixed view · Visible Tags only  ·  keep camera](./assets/controls.svg)

- **Active Section Planes** remembers cuts by context. **Axes Location** stores the drawing frame. **Style and Fog**, **Shadow Settings** and **Environment Settings** capture separate display choices.

- To revise, activate the scene, change the view and click **Update Scene**. In the update dialog select just the properties to refresh, such as Visible Tags, preserving the stored camera.

- The permanent property boxes control future recall. The update dialog controls this write. **Update Scene Thumbnail** refreshes only the preview. Geometry edits remain visible in every scene.
