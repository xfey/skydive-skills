---
name: sketchup-camera-walk
title: "Eye height, Look Around and Walk"
description: "Place a camera relative to a surface and control travel speed independently of viewing direction."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Position Camera", "Look Around", "Walk", "Eye Height"]
sources:
  - title: "SketchUp · Walking through a Model"
    url: "https://help.sketchup.com/en/sketchup/walking-through-model"
  - title: "SketchUp · Viewing a Model"
    url: "https://help.sketchup.com/en/sketchup/viewing-model"
---

# Eye height, Look Around and Walk

**Camera → Position Camera** places the eye above a clicked surface. Enter `1600mm` in **Eye Height** for a precise offset above that surface.

- For a specific sightline, press at the camera position and drag toward the target. Release to aim, then enter the desired eye height.

- **Look Around** activates after placement. Drag sideways to turn or vertically to tilt from the same eye point. Orbit instead pivots around geometry.

![Position  ·  eye height · Walk  ·  climb a slope](./assets/controls.svg)

- **Camera → Walk** starts at the current eye. Drag above or below the crosshair to travel forward or backward. Greater displacement increases speed. Return to the crosshair to slow down.

- Hold **Shift** to move vertically or **⌥** (Windows **Ctrl**) to run. Normal walking follows slopes and stops at obstructions. On Windows **Alt** temporarily allows passage through walls.
