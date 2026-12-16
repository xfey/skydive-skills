---
name: kicad-step-export
title: "STEP body, components and conductor export"
description: "Control model content and mechanical origin when handing off a board assembly."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "STEP", "3D Export", "Conductor Layers", "Model Substitution"]
sources:
  - title: "KiCad 9.0 · PCB Editor · 3D model exporter (STEP / GLB / BREP / XAO / PLY / STL)"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#_3d-export"
  - title: "KiCad 9.0 · PCB Editor · Conductor options"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#conductor_options"
  - title: "KiCad 9.0 · PCB Editor · Other options"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#other_options"
---

# STEP body, components and conductor export

In the PCB Editor open **File → Export → STEP / GLB / BREP / XAO / PLY / STL** and select STEP. Board geometry uses `Edge.Cuts` and stackup thickness.

- **Board body** exports the substrate. Choose whether to cut via holes and include component bodies. Filter DNP or unspecified components separately.

- **Substitute similarly named models** looks for matching STEP files for WRL references. Missing substitutes can leave components absent.

![Board body · Components · CAD origin](./assets/controls.svg)

- **Conductors** can include pads, routes, vias, zones and internal layers. Fusing intersecting shapes increases export time. Omit unnecessary copper for enclosure checks.

- **Coordinates** sets the assembly datum. If the outline fails to chain, inspect endpoints in DRC before increasing the chaining tolerance.
