---
name: cinema-4d-snap-workplane
title: "Snapping, quantized transforms and workplanes"
description: "Use a geometric target for contact, an interval for repeated moves or a custom construction plane for tilted surfaces."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Point Snap", "Quantize", "Workplane"]
sources:
  - title: "Cinema 4D 2026 · Keyboard Shortcuts"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Shortcuts.html"
  - title: "Cinema 4D 2026 · Modeling Settings · Snap"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DMODELING-SNAP_SETTINGS.html"
  - title: "Cinema 4D 2026 · Modeling Settings · Quantize"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DMODELING-QUANTIZE_SETTINGS.html"
  - title: "Cinema 4D 2026 · Workplanes"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/51893.html"
---

# Snapping, quantized transforms and workplanes

Use a geometric target for contact, an interval for repeated moves or a custom construction plane for tilted surfaces.

- Open **Modeling Settings** with **⇧M**. **⇧S** toggles Snap. Enable only the needed targets, such as Point or Edge Midpoint, to reduce competing hits inside the snap radius.

- **2D** matches the projected position and retains depth. **3D** moves onto the spatial target. Tool Specific Snap saves separate targets for the active tool.

![Point Snap (3D) · Quantize (15° × 4 = 60°) · Workplane (⇧X)](./assets/controls.svg)

- Toggle **Quantize** with **⇧Q**. Set Move in scene units, Scale in percent and Rotate in degrees. A 15° interval gives six steps per quarter turn.

- Select a face and run **⇧C → Align Workplane to Selection**. **⇧X** locks the plane. **Align Selection to Workplane** reverses the operation and moves the components.
