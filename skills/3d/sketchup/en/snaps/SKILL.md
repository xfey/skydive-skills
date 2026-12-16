---
name: sketchup-snaps
title: "Snaps for position and orientation"
description: "Create reusable attachment points that bring a group into alignment as it moves."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Snaps", "Alignment Direction", "Rotation Grip", "Move"]
sources:
  - title: "SketchUp · Snaps"
    url: "https://help.sketchup.com/en/sketchup/snaps"
  - title: "SketchUp · Moving Entities Around"
    url: "https://help.sketchup.com/en/sketchup/moving-entities-around"
  - title: "SketchUp · Flipping, Mirroring, and Rotating"
    url: "https://help.sketchup.com/en/sketchup/flipping-mirroring-rotating-and-arrays"
---

# Snaps for position and orientation

Open a group or component for editing, then right-click → **Make/Edit Snaps**. A Snap stores an attachment point and orientation. Add several to the same object to support different placements.

- Infer a midpoint, center or intersection, then click to place the disk. Its central dot is the connection point. The front side is the active mating side.

- Set the **Alignment Direction** using the rotation grip. This direction controls twist when the disk meets a target. A correct center can still produce a quarter-turn error if the direction is wrong.

![Center and alignment grip · Move  ·  mate two snaps](./assets/controls.svg)

- With **Move** (`M`), pick up the closed object at its Snap and bring it to another Snap, face or edge. Click when the preview shows the intended alignment.

- In **Make/Edit Snaps**, tap **⌥** (Windows **Ctrl**) to cycle to Modify or Erase. In Modify, hover and press **⌘** (Windows **Alt**) to reverse orientation.

- Open the object and use **Select** to expose its Snaps. Move or copy them like other internal entities. Editing the definition also changes its other instances.
