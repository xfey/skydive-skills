---
name: sketchup-texture-pins
title: "Fixed and free texture pins"
description: "Rotate a tile about a datum, shear one axis or rectify a photographed quadrilateral."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Texture Position", "Fixed Pins", "Free Pins", "Shear"]
sources:
  - title: "SketchUp · Positioning Textures"
    url: "https://help.sketchup.com/en/sketchup/positioning-textures"
  - title: "SketchUp · Importing and Using 2D Images"
    url: "https://help.sketchup.com/en/sketchup/importing-and-using-2d-images"
  - title: "SketchUp · Editing Materials"
    url: "https://help.sketchup.com/en/sketchup/editing-materials"
---

# Fixed and free texture pins

**File → Import → Use as Texture** places an image on a face. Right-click the textured face → **Texture → Position**. Open its container first if the submenu is absent.

- In **Fixed Pins**, drag the red pin to translate. Use a recognizable feature as the anchor. Drag green around red to rotate, or away from red to enlarge the pattern.

- The blue pin changes scale along one direction or shears the tile. Yellow distorts perspective. Use the grid to see whether adjacent repeats still meet.

![Fixed  ·  red pivot, green grip · Free  ·  rectify four corners](./assets/controls.svg)

- Right-click the grid and clear **Fixed Pins** for four white free pins. Click and release a pin to lift it, then click a feature in the source image to replant it.

- Drag each planted pin to the corresponding model corner. Keep corners in perimeter order to avoid folding the image. This maps a photographed quadrilateral to the face.

- Right-click for **Rotate**, **Flip** or **Reset**. Click outside the grid to commit. Other faces using the same material retain their own positioning.
