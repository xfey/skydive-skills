---
name: kicad-viewer-navigation
title: "3D navigation, layer toggles and flipped views"
description: "Inspect both sides of a board while preserving component placement."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["3D Viewer", "Flip Board View", "Orbit", "Appearance", "Layer Visibility"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Navigating the 3D view"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#navigating_the_3d_view"
  - title: "KiCad 9.0 · PCB Editor · Appearance Manager"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#appearance_manager"
  - title: "KiCad 9.0 · PCB Editor · Layer controls"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#layer_controls"
---

# 3D navigation, layer toggles and flipped views

Open **View → 3D Viewer** with **⌥3** (**Alt+3** on Windows/Linux) from the PCB Editor. Drag with the left mouse button to orbit and scroll to zoom.

- **Space** places the orbit pivot under the cursor. Center it over a component to inspect the seating plane at high zoom.

- **Appearance** toggles copper, solder mask, silkscreen and model categories separately. Hide SMD or through-hole bodies to see obscured pads.

![Front view · Models hidden · Back view](./assets/controls.svg)

- **F** in the 3D Viewer flips the board view. In the PCB Editor use **View → Flip Board View** for a mirrored view that retains active-layer ordering.

- **F over a footprint** in the PCB Editor moves the actual part to the opposite side. Use the view command when reading bottom-side markings.
