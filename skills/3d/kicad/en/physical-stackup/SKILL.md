---
name: kicad-physical-stackup
title: "Physical stackup and routing layer pairs"
description: "Set copper order and dielectric thickness, then choose which routing layers alternate."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Board Setup", "Physical Stackup", "Dielectric", "Set Layer Pair"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Configuring board stackup and physical parameters"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#board-setup-stackup"
  - title: "KiCad 9.0 · PCB Editor · Board layers"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#board_layers"
  - title: "KiCad 9.0 · PCB Editor · Layer Pairs"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#layer_pairs"
---

# Physical stackup and routing layer pairs

In the PCB Editor open **File → Board Setup → Board Stackup → Physical Stackup**. Set the even copper layer count before routing.

- **F.Cu** and **B.Cu** bound the internal copper layers. Use **Board Editor Layers** for technical layer availability and custom names.

- **Dielectrics** separate copper layers. Enter material, thickness and relative permittivity. Lock fixed thicknesses before adjusting unlocked layers to meet the board total.

![Copper order · Core thickness · Routing pair](./assets/controls.svg)

- **Board thickness** affects 3D export and via-length calculations. A routing pair only selects destination layers and leaves the physical stack unchanged.

- **Route → Set Layer Pair** also opens from the two-color toolbar swatch. **Shift+V** cycles enabled presets in 9.0. **V** during routing inserts a via and switches sides of the pair.
