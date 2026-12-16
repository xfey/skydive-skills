---
name: kicad-gerbview
title: "GerbView layer registration and aperture inspection"
description: "Overlay plotted artwork with drill data and isolate aperture or polarity issues."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["GerbView", "Gerber Viewer", "D Codes", "Excellon", "Compare Mode"]
sources:
  - title: "KiCad 9.0 · GerbView · Top toolbar"
    url: "https://docs.kicad.org/9.0/en/gerbview/gerbview.html#top_toolbar"
  - title: "KiCad 9.0 · GerbView · Layers Manager"
    url: "https://docs.kicad.org/9.0/en/gerbview/gerbview.html#layers_manager"
  - title: "KiCad 9.0 · GerbView · Tools menu"
    url: "https://docs.kicad.org/9.0/en/gerbview/gerbview.html#tools_menu"
---

# GerbView layer registration and aperture inspection

Launch **Gerber Viewer** from the Project Manager. Load Gerber artwork and Excellon files using their separate toolbar buttons or open a fabrication ZIP.

- **Layers Manager** marks the active layer with an arrow. Toggle visibility and double-click a color swatch to distinguish holes, lands and outline.

- **Compare mode** emphasizes differences between overlapping layers. Check several distant holes for constant offset, scale errors or mirroring.

![Overlay · Aligned drill · Offset drill](./assets/controls.svg)

- **D Codes** identify apertures. Use **Tools → List DCodes** to inspect definitions. Ghost negative objects to see where clear regions remove material.

- **X2** data enables net or component highlighting when attributes exist. GerbView’s PCB export can lose negative geometry and cannot reconstruct the original design intent.
