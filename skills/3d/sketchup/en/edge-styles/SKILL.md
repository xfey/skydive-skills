---
name: sketchup-edge-styles
title: "Profiles, Back Edges and depth cues"
description: "Separate hidden edges, silhouette weight and endpoint emphasis from actual linework."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Edge Settings", "Profiles", "Back Edges", "Depth Cue", "Endpoints"]
sources:
  - title: "SketchUp · Edge Styles"
    url: "https://help.sketchup.com/en/sketchup/edge-styles"
  - title: "SketchUp · Creating and Editing a Style"
    url: "https://help.sketchup.com/en/sketchup/creating-and-editing-style"
  - title: "SketchUp · Default Keyboard Shortcuts"
    url: "https://help.sketchup.com/en/default-keyboard-shortcuts"
---

# Profiles, Back Edges and depth cues

**Window → Styles** (Windows **Window → Default Tray → Styles**) → **Edit → Edge Settings** controls line display. Enable **Edges** for ordinary model boundaries.

- **Profiles** thickens silhouettes and exposed outlines in pixels. Start at 2 px to distinguish them from interior edges. A silhouette changes as the camera moves.

- **Back Edges** (`K`) draws obscured edges dashed. It disables **X-Ray**. For a continuous solid drawing without interior references, toggle it off.

![Profiles  ·  silhouette · K  ·  hidden edges dashed](./assets/controls.svg)

- **Depth Cue** weights near edges more heavily. Enter the foreground width. **Endpoints** thickens the ends of each segment, so segmented circles may develop dark dots.

- **Extension** draws past endpoints without moving the snap location. **Jitter** adds offset strokes. Disable both when the displayed junction should match the exact intersection.

- Choose **Color → By Axis** to spot off-axis edges, then return to **All Same**. Use **Update Style with Changes** to preserve the settings.
