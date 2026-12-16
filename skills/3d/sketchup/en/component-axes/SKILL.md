---
name: sketchup-component-axes
title: "Component axes, gluing and cut openings"
description: "Place the insertion point and align a cutting loop with the component’s gluing plane."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Set Component Axes", "Glue To", "Cut Opening", "Change Axes"]
sources:
  - title: "SketchUp · Creating a Basic Component"
    url: "https://help.sketchup.com/en/sketchup/creating-basic-component"
  - title: "SketchUp · Adjusting a Components Insertion Point"
    url: "https://help.sketchup.com/en/sketchup/adjusting-components-insertion-point"
  - title: "SketchUp · Component Axes"
    url: "https://help.sketchup.com/en/sketchup/component-axes"
---

# Component axes, gluing and cut openings

In **Edit → Make Component** (`G`), click **Set Component Axes**. Set the origin where the cursor should pick up future insertions. Click along red and then toward green.

- The local red–green plane is the gluing plane. Blue is its normal. For a face-mounted component put the contact edges on that plane with positive blue pointing away from the host.

- **Glue To** restricts placement to **Any**, **Horizontal**, **Vertical** or **Sloped** faces. Choose **None** for free placement. A glued instance follows its host face when that face moves.

![Local Z  ·  face normal · Cut Opening  ·  one face](./assets/controls.svg)

- Enable **Cut Opening** with gluing active. Include a closed loop of edges directly in the component at local Z = 0. Insert onto a face within that face’s editing context.

- Only the host face opens. A parallel rear face requires its own cut. Moving or deleting the glued instance restores the old opening in the host.

- For an existing definition use right-click → **Change Axes**. Recheck insertion and local scaling directions, especially for components referenced by axis-based attributes.
