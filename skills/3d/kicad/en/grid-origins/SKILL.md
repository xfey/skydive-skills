---
name: kicad-grid-origins
title: "Grid snapping and coordinate origins"
description: "Set placement increments and distinguish grid, relative and manufacturing coordinates."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Grid Origin", "Snapping", "Drill Origin", "Relative Coordinates"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Grids and snapping"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#grids-and-snapping"
  - title: "KiCad 9.0 · PCB Editor · Grid settings"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#grid_settings"
  - title: "KiCad 9.0 · PCB Editor · Origin & axes"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#origin_axes"
---

# Grid snapping and coordinate origins

Use the PCB Editor’s top **Grid** selector or right-click **Grid**. **N** and **Shift+N** cycle available spacings in opposite directions.

- **Grid overrides** apply object-specific pitches. A footprint can follow a coarser pitch than a track while overrides are enabled.

- **Place → Grid Origin** shifts the grid lattice. During routing hold **⌘** (**Ctrl** on Windows/Linux) to bypass grid snapping or **Shift** to bypass magnetic object snaps.

![Grid origin · Relative Δ · Output origin](./assets/controls.svg)

- **Space** zeros the relative distance readout at the cursor. This gives a temporary measurement reference without moving any objects.

- **Place → Drill/Place File Origin** defines the optional output datum. Select it consistently in plot, drill and position exports to preserve registration.
