---
name: sketchup-face-orientation
title: "Monochrome inspection and face normals"
description: "Locate reversed faces under textures and propagate a known outward orientation."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Monochrome", "Reverse Faces", "Orient Faces", "Normals"]
sources:
  - title: "SketchUp · Orienting Faces"
    url: "https://help.sketchup.com/en/3d-warehouse/orienting-faces"
  - title: "SketchUp · Entity Context Menus"
    url: "https://help.sketchup.com/en/context-menu-items-entities"
  - title: "SketchUp · Face Styles"
    url: "https://help.sketchup.com/en/face-style"
---

# Monochrome inspection and face normals

**View → Face Style → Monochrome** displays the style’s front and back colors. Default styles often use light fronts and blue-gray backs. Materials remain assigned.

- Each face has one front normal. On a closed shell the front should point out of the solid, including toward the empty space inside an opening.

- Open the group or component. Right-click an inverted face → **Reverse Faces**. On a multiple selection this flips every selected face, including any that were already correct.

![Mixed normals · Orient from a correct face](./assets/controls.svg)

- Right-click one correctly facing seed → **Orient Faces**. SketchUp carries its winding across adjacent faces. Repeat for disconnected shells and separate editing contexts.

- If propagation stalls, inspect junctions with **View → Hidden Geometry**. An interior partition can put three faces on an edge. Remove the unwanted partition and orient again.

- Return to **Shaded with Textures**. Front and back can carry different materials, so sample and repaint the outward side where needed before mesh export.
