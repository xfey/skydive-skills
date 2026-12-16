---
name: kicad-measure-dimensions
title: "Temporary measurements and persistent dimensions"
description: "Read an angle or distance and place a dimension on a documentation layer."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Measure Tool", "Aligned Dimensions", "Orthogonal Dimensions", "⌘⇧M (Ctrl+Shift+M)"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Measurement tool"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#measurement-tool"
  - title: "KiCad 9.0 · PCB Editor · Dimensions"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#dimensions"
  - title: "KiCad 9.0 · PCB Editor · Dimension format options"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#dimension_format_options"
---

# Temporary measurements and persistent dimensions

Use **Inspect → Measure Tool** in the PCB Editor, **⌘⇧M** (**Ctrl+Shift+M** on Windows/Linux). Click a start and endpoint.

- **ΔX and ΔY** are axis projections. The radial distance is `√(ΔX² + ΔY²)`. Offsets of 3 mm and 4 mm give a 5 mm span.

- **Angle** is relative to horizontal. Snap to pad centers for pitch or to contour endpoints for board size. Leaving the tool clears the overlay.

![Axis offsets · Direct distance · Dimension line](./assets/controls.svg)

- **Place → Draw Dimensions** creates a persistent object. Aligned dimensions follow the measured direction. Orthogonal dimensions project onto one axis.

- **E** changes units, precision, arrows and text position. Keep dimension graphics on a drawing layer such as `User.Drawings`, clear of `Edge.Cuts`.
