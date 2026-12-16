---
name: kicad-selection-appearance
title: "Selection filters, layer visibility and presets"
description: "Pick specific object types on dense boards and recall useful display combinations."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Selection Filter", "Appearance", "Layer Presets", "Viewports"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Selection and the selection filter"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#selection"
  - title: "KiCad 9.0 · PCB Editor · Layer controls"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#layer_controls"
  - title: "KiCad 9.0 · PCB Editor · Layer presets"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#layer_presets"
---

# Selection filters, layer visibility and presets

In the PCB Editor use **Appearance** on the right for display and the **Selection Filter** below it for mouse picking.

- **All items** clears or restores the type set. Enable just pads to pick a pad inside a footprint. Locked items have a separate selection gate.

- **Box direction** changes inclusion. Drag left to right to enclose whole objects, right to left to include anything crossed.

![Enclosed · Crossing · Active layer](./assets/controls.svg)

- **Layers** uses the row to activate a layer and its visibility control to hide it. Dim or hide inactive layers to isolate overlapping geometry.

- **Presets** recall layer and object visibility. **Viewports** store zoom and position, useful for returning to the same area under different presets.
