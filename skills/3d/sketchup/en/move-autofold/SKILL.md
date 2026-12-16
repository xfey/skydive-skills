---
name: sketchup-move-autofold
title: "Move anchors, stretching and Auto-Fold"
description: "Use two reference points for translation and control creases when vertices leave a plane."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Move", "Auto-Fold", "Stretch", "Inference"]
sources:
  - title: "SketchUp · Moving Entities Around"
    url: "https://help.sketchup.com/en/sketchup/moving-entities-around"
  - title: "SketchUp · Stretching Geometry"
    url: "https://help.sketchup.com/en/sketchup/stretching-geometry"
  - title: "SketchUp · Introducing Drawing Basics and Concepts"
    url: "https://help.sketchup.com/en/sketchup/introducing-drawing-basics-and-concepts"
---

# Move anchors, stretching and Auto-Fold

**Tools → Move** (`M`) acts on the preselection. Pick a known anchor, then click its destination. Both points can lie away from the selection to transfer an existing displacement.

- With nothing selected, hover to pick a vertex, edge, face or closed object. Moving an endpoint stretches every connected edge. Moving a group translates its contents together.

- Tap **↑** to constrain the move to blue, then hover over a vertex at the target elevation. Or move along an inferred direction and type `250mm` to set the travel distance.

![Anchor → destination · Auto-Fold  ·  new crease](./assets/controls.svg)

- For exact coordinates in a millimeter model, enter `[300,0,500]` to place the anchor relative to the model origin or `<300,0,500>` to move it by that vector from its starting position.

- SketchUp keeps each face planar. If a corner cannot move out of plane, tap **⌘** (Windows **Alt**) for **Auto-Fold** and move again. New edges divide the warped face into flat facets.

- To choose the fold yourself, draw a diagonal before moving. **View → Hidden Geometry** reveals softened creases. Erasing a crease between noncoplanar facets removes their faces.

- A plus at the cursor means **Copy**, toggled with **⌥** (Windows **Ctrl**). Return to ordinary Move to stretch the original.
