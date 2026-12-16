---
name: kicad-track-editing
title: "Track dragging and bulk width changes"
description: "Reshape a connected route or edit a filtered set of track and via properties."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Track & Via Properties", "Drag Free Angle", "Break Track", "Track Width"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Modifying tracks"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#modifying-tracks"
  - title: "KiCad 9.0 · PCB Editor · Editing track and via properties"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#track-and-via-properties"
  - title: "KiCad 9.0 · PCB Editor · Bulk editing tracks and vias"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#bulk-editing-tracks-and-vias"
---

# Track dragging and bulk width changes

Select a PCB track segment. Press **U** to expand to the nearest junctions, then **U** again to extend across connected layers.

- **D** drags one or more tracks with the 45° router. **G** creates a free-angle bend and highlights collisions. **M** leaves unselected neighbors behind.

- **Break Track** on the context menu inserts a split under the pointer. Reshape one part or assign a different width to that section.

![Selected span · Drag corner · Width change](./assets/controls.svg)

- **E** opens track and via properties. Set endpoints, width and layer for tracks, or diameter, hole and span for vias. Common edits apply across the selection.

- **Edit → Edit Track & Via Properties** filters by net, class, layer or selection. Choose the scope and apply explicit sizes or restore net class values.
