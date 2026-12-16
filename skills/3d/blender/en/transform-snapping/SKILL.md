---
name: blender-transform-snapping
title: "Snap bases, geometry targets and grid increments"
description: "Choose which point moves to the target and switch between absolute and relative grid placement."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Snapping", "Snap Base", "Grid", "Vertex"]
sources:
  - title: "Blender 4.5 · Snapping"
    url: "https://docs.blender.org/manual/en/4.5/editors/3dview/controls/snapping.html"
  - title: "Blender 4.5 · Snap"
    url: "https://docs.blender.org/manual/en/4.5/scene_layout/object/editing/snap.html"
---

# Snap bases, geometry targets and grid increments

The base belongs to the moving selection. The target comes from the geometry under the pointer or the grid.

- In the 3D Viewport header **Shift+Tab** toggles the magnet. **Ctrl** temporarily reverses it during **G**, **R** or **S**. Open the popover with **Ctrl+Shift+Tab**.

- Under **Snap Base** choose **Active** for the active object origin or active mesh element, **Center** for the pivot or **Closest** for the nearest selected vertex.

- For an explicit source press **G**, then **B**, click the base point and move to a **Vertex** or **Edge** target. Confirm again to place it.

![Relative and absolute snap positions](./assets/controls.svg)

- **Increment** starts its grid at the original position. **Grid** uses the visible grid. With step 1 and X = 0.2, the next positive X values are 1.2 and 1 respectively.

- For surface placement choose **Face** with **Align Rotation to Target**. In Edit Mode **Face Project** projects selected vertices individually and can change their spacing.
