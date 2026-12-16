---
name: sketchup-outliner
title: "Outliner hierarchy and editing visibility"
description: "Reparent nested objects and isolate the open component without changing stored visibility."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Outliner", "Hierarchy", "Hide Rest of Model", "Hide Similar Components"]
sources:
  - title: "SketchUp · Hierarchies in the Outliner"
    url: "https://help.sketchup.com/en/sketchup/working-hierarchies-outliner"
  - title: "SketchUp · Grouping Geometry"
    url: "https://help.sketchup.com/en/sketchup/grouping-geometry"
  - title: "SketchUp · Editing All Instances of a Component"
    url: "https://help.sketchup.com/en/sketchup/editing-all-instances-component"
---

# Outliner hierarchy and editing visibility

**Window → Outliner** (Windows **Window → Default Tray → Outliner**) lists groups, components and section planes. Expand a disclosure arrow to see descendants.

- Click a row to select it in the model. Give instances distinct names in **Entity Info** to separate placements that share a definition. Use the filter to narrow long branches.

- Drag a row onto a new parent and release when that parent highlights. Drop onto an ancestor to move it up a level. The new indentation shows which edit context contains the object.

![Before  ·  child of A · After  ·  child of B](./assets/controls.svg)

- Reparenting inside a shared definition affects other instances of the parent. Use **Make Unique** on that parent first if only one branch should change.

- The eye hides the whole branch. An invisible parent or tag can keep a child invisible even with the child’s eye enabled. Double-click a group or component to edit it.

- During editing use **View → Component Edit → Hide Rest of Model** for surroundings and **Hide Similar Components** for other instances of the same definition. These apply while editing.
