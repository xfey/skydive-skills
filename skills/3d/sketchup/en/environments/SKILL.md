---
name: sketchup-environments
title: "Environment rotation, reflections and sun"
description: "Control background visibility, reflection brightness and shadow direction separately."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Environments", "HDRI", "Skydome", "Reflections"]
sources:
  - title: "SketchUp · Adding an Environment to a Model"
    url: "https://help.sketchup.com/en/sketchup/adding-environment-to-models"
  - title: "SketchUp · Face Styles"
    url: "https://help.sketchup.com/en/face-style"
  - title: "SketchUp · Editing Materials"
    url: "https://help.sketchup.com/en/sketchup/editing-materials"
---

# Environment rotation, reflections and sun

**Window → Environments** (Windows **Window → Default Tray → Environments**, 2025+) → **Select** applies a library thumbnail to the model. Switch to **Photoreal Materials** to see the lighting response.

- Create a custom environment from a 360° high dynamic range panorama in HDR or OpenEXR format. The panorama represents distant surroundings from one viewpoint.

- Under **Edit**, rotate **Rotation Angle** to move the light pattern and reflection landmarks around the model without changing camera position.

![Skydome  ·  backdrop · Sun direction and shadow](./assets/controls.svg)

- Clear **Use Environment as Skydome** to hide the panorama while retaining lighting. **Use Environment for Reflections** controls whether the environment appears in reflected light.

- Adjust **Skydome Exposure** for the visible backdrop and **Reflections Exposure** for reflected brightness. Vary one while watching an unchanged material to distinguish the two.

- **Set Sun Location** activates shadows. Place the sun marker on the bright source in the preview, or keep a location and time-based sun for a geographic shadow study.
