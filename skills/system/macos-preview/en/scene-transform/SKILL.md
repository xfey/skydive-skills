---
name: macos-preview-scene-transform
title: "3D manipulators, snapping and stage size"
description: "Constrain a transform to an axis, duplicate a prim or reorient a scene in macOS 27."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS 27"
category: system
lang: en
os: [macos]
tags: ["3D Manipulator", "Adjust Pivot", "Show Object Properties"]
sources:
  - title: "Edit a 3D file · Apple Support"
    url: "https://support.apple.com/guide/preview/edit-a-3d-file-prvw9zyuz8m/mac"
  - title: "Keyboard shortcuts · Apple Support"
    url: "https://support.apple.com/guide/preview/keyboard-shortcuts-cpprvw0003/mac"
---

# 3D manipulators, snapping and stage size

Constrain a transform to an axis, duplicate a prim or reorient a scene in macOS 27.

1. Select a prim and choose `Tools > 3D Manipulator`. Use `⌥W` for **Move**, `⌥E` for **Rotate** or `⌥R` for **Scale**.

2. Drag red for X, green for Y or blue for Z. Use **Adjust Pivot** in the same menu to change the center of rotation.

3. `⌥`-drag a transform handle to duplicate the prim. In Move mode `⇧`-drag the gray screen-space handle to snap it to another surface.

![Move · ⌥W  /  Rotate · ⌥E  /  Scale · ⌥R](./assets/diagram.svg)

4. `Tools > Show Object Properties` accepts numeric XYZ values. Enter rotation in degrees. **Constrain proportions** preserves the ratio between axes.

5. To change the whole stage choose `Tools > Adjust Size`. Set **Orientation** to **Y Up** or **Z Up**, choose **Units** and edit **Content Size**.

6. Preview edits single-layer USD, USDA, USDC and USDZ directly. Editing a multilayer USD creates a copy on the first change.
