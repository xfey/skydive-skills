---
name: kicad-placement-files
title: "Pick-and-place positions, sides and rotation"
description: "Export placement data relative to an agreed datum with explicit assembly exclusions."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Component Placement", ".pos", "Pick-and-Place", "Gerber X3"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Component placement files"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#component_placement_files"
  - title: "KiCad 9.0 · PCB Editor · Footprint attributes"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#footprint-attributes"
---

# Pick-and-place positions, sides and rotation

In the PCB Editor open **File → Fabrication Outputs → Component Placement (.pos, .gbr)**. Select ASCII `.pos`, CSV or Gerber X3 and the required units.

- **Origin** can use page coordinates or the drill/place datum. Positions follow footprint origins, so an off-center library anchor affects pick coordinates.

- **SMD-only** filters by footprint attribute. Excluding all through-hole pads can also remove mixed-technology SMD parts. Check DNP and position-file exclusions separately.

![Placement origin · Rotation · Bottom side](./assets/controls.svg)

- **Sides** can share one file or use separate files. Negative X for the bottom side changes the coordinate convention. Match the assembler’s expected transform.

- **Rotation** follows footprint orientation. Compare pin one on a known asymmetric footprint on each side with the assembly drawing to detect zero-angle differences.
