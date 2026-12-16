---
name: sketchup-model-annotations
title: "SketchUp text, leaders and linked dimensions"
description: "Choose screen notes, model-linked measurements or extruded text geometry."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Text", "Leader", "3D Text", "Dimensions"]
sources:
  - title: "SketchUp · Adding Text, Labels, and Dimensions to a Model"
    url: "https://help.sketchup.com/en/sketchup/adding-text-labels-and-dimensions-model"
  - title: "SketchUp · Managing Units of Measurement"
    url: "https://help.sketchup.com/en/managing-units-measurement"
  - title: "SketchUp · Inspecting an Entity"
    url: "https://help.sketchup.com/en/sketchup/inspecting-entity"
---

# SketchUp text, leaders and linked dimensions

**Tools → Text** creates a screen note when you click empty space. Type the text and click outside to finish. Orbiting leaves the note at the same screen position.

- Start on an entity for a leader. Move outward, click to place the text and accept or replace the suggested value. The arrow follows the attachment point as the view changes.

- **Tools → Dimensions** measures two endpoints or an edge. Pull the dimension line away and click. Selecting a circle or arc gives a diameter or radius measurement.

![Leader  ·  model anchor · Dimension  ·  linked endpoints](./assets/controls.svg)

- Linked dimensions update as their references move. **Window → Model Info → Units** controls readout precision. Use **Entity Info** to adjust a selected dimension’s font or endpoint style.

- Under **Model Info → Dimensions**, set defaults for new dimensions. Use **Select All Dimensions → Update Selected Dimensions** to apply them to existing annotations.

- **Tools → 3D Text** creates geometry. Set height, enable **Filled** for faces and **Extruded** for depth, then click **Place**. Clear Filled for edge outlines only.
