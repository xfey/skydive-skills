---
name: sketchup-match-photo
title: "Match Photo vanishing bars and scale"
description: "Recover camera orientation from perpendicular directions and register a photograph to geometry."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Match Photo", "Vanishing Point", "Origin", "Project Textures"]
sources:
  - title: "SketchUp · Photo Matching"
    url: "https://help.sketchup.com/en/sketchup/matching-photo-model-or-model-photo"
  - title: "SketchUp · Importing and Using 2D Images"
    url: "https://help.sketchup.com/en/sketchup/importing-and-using-2d-images"
  - title: "SketchUp · Viewing a Model"
    url: "https://help.sketchup.com/en/sketchup/viewing-model"
---

# Match Photo vanishing bars and scale

**Camera → Match New Photo** or **File → Import → New Matched Photo** creates a scene. Use an uncropped image showing two perpendicular directions, with long visible parallel edges in each.

- Drag the ends of both red bars onto two lines parallel in real-world X. Fit the green pair to world Y. Each pair converges to its own vanishing point. The horizon follows the pair of points.

- Place the axes origin on a known corner shared by photo and model. Check the blue axis against vertical edges. Refine long bars before adjusting scale.

![Two vanishing points · Origin and vertical scale](./assets/controls.svg)

- Drag along the blue axis until a known model length matches the photo. For new geometry set grid **Spacing** to a known interval and fit the grid. Click **Done**.

- Trace from the origin along inferred axes. Orbit to inspect depth, then click the matched scene tab to restore the exact camera and image overlay.

- Use **Match Photo → Project Textures From Photo** with aligned geometry. Only the photographed side supplies useful pixels. Hidden or sharply oblique faces need another view or material.
