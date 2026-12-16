---
name: sketchup-groups-components
title: "Sticky geometry, groups and shared definitions"
description: "Choose an editing boundary and control whether copies inherit geometry changes."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Make Group", "Make Component", "Make Unique", "Explode"]
sources:
  - title: "SketchUp · Grouping Geometry"
    url: "https://help.sketchup.com/en/sketchup/grouping-geometry"
  - title: "SketchUp · Creating a Basic Component"
    url: "https://help.sketchup.com/en/sketchup/creating-basic-component"
  - title: "SketchUp · Changing a Single Component Instance"
    url: "https://help.sketchup.com/en/sketchup/changing-single-component-instance"
---

# Sticky geometry, groups and shared definitions

**Edit → Make Group** isolates a selection. Raw edges and faces in one context stick together. A new line across a face can split it and moving a shared edge stretches both sides.

- Triple-click connected geometry before grouping. If it already touches other work, select the intended faces and boundaries manually. Copied groups can be edited independently.

- **Edit → Make Component** (`G`) creates a named definition. Keep **Replace selection with component** checked to turn the current selection into its first instance.

![Groups  ·  independent edits · Components  ·  shared edit](./assets/controls.svg)

- Double-click a component to edit its contents across all linked instances. Move, rotate or scale a closed instance to adjust only its placement or size.

- Right-click → **Make Unique** before opening an instance to fork its definition. Nested components can still share definitions. Make the child unique too if its geometry must diverge.

- Click outside to close. **Explode** returns contents to the parent context, where loose edges can stick again. **Lock** protects the closed object from accidental transforms.
