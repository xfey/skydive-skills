---
name: sketchup-inference-locks
title: "Inference locks and drawing planes"
description: "Hold a direction while borrowing an endpoint or align a drawing plane to an inclined face."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Inference Engine", "Shift", "Line", "Parallel"]
sources:
  - title: "SketchUp · Introducing Drawing Basics and Concepts"
    url: "https://help.sketchup.com/en/sketchup/introducing-drawing-basics-and-concepts"
  - title: "SketchUp · Default Keyboard Shortcuts"
    url: "https://help.sketchup.com/en/default-keyboard-shortcuts"
---

# Inference locks and drawing planes

**Getting Started → Line** (`L`) starts at a click. Pause over an endpoint or midpoint until its tooltip appears, then move away to draw from that reference.

- Hold **Shift** when the desired inference appears. A bold line confirms the lock. Hover over another vertex to project its position onto the locked line, then click.

- Tap **→** for red X, **←** for green Y or **↑** for blue Z in the current drawing axes. Tap the same arrow again to release.

![→ X   ·   ← Y   ·   ↑ Z · ↓  Parallel to reference](./assets/controls.svg)

- Hover over an edge to acquire it. Move parallel or perpendicular and tap **↓** to lock the magenta inference. Read the tooltip to distinguish the two.

- For **Circle** or **Rotate**, the arrow sets the plane normal. **↑** gives a red–green plane. Lock before moving the center to a different face.

- After the first Line click, tap **⌘** (Windows **Alt**) to cycle through all linear inferences, none and parallel/perpendicular only. Point snaps remain available.
