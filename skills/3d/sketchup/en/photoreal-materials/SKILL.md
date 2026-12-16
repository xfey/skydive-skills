---
name: sketchup-photoreal-materials
title: "PBR maps and photoreal materials"
description: "Set metallic response, roughness and surface detail under environment lighting in SketchUp 2025 and later."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Photoreal Materials", "PBR", "Roughness", "Metalness", "Normal"]
sources:
  - title: "SketchUp · Editing Materials"
    url: "https://help.sketchup.com/en/sketchup/editing-materials"
  - title: "SketchUp · Face Styles"
    url: "https://help.sketchup.com/en/face-style"
  - title: "SketchUp · Adding an Environment to a Model"
    url: "https://help.sketchup.com/en/sketchup/adding-environment-to-models"
---

# PBR maps and photoreal materials

**View → Face Style → Photoreal Materials** (2025+) displays physically based rendering maps. Choose an **Environment** with recognizable light and dark regions to judge reflections.

- Sample the material with `B` → **Materials → Edit → Photoreal Textures**. Assign the matching image to each channel. Keep their tile sizes, orientation and seams aligned with the base texture.

- **Metalness** increases the metallic character and colors reflections with the base color. **Roughness** spreads reflections. Low roughness produces sharp highlights, high roughness a broad matte response.

![Low roughness  ·  tight reflection · High roughness  ·  broad reflection](./assets/controls.svg)

- Use **Invert Roughness** when the source describes gloss, with brighter pixels meaning smoother areas. Judge the result while rotating the environment with the camera fixed.

- **Normal** strength changes apparent relief without altering silhouettes. The material **Ambient Occlusion** map darkens mapped recesses. It is separate from scene-wide contact shading in Face Settings.
