---
name: kicad-model-alignment
title: "STEP and WRL model alignment"
description: "Register a 3D model to the footprint anchor, board plane and pin-one direction."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Footprint Editor", "3D Models", "STEP", "WRL", "Offset"]
sources:
  - title: "KiCad 9.0 · PCB Editor · 3D models"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#footprint-3d-models"
  - title: "KiCad 9.0 · PCB Editor · Embedding files in footprints"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#fp-embedding-files"
  - title: "KiCad 9.0 · PCB Editor · 3D Viewer"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#threed-viewer"
---

# STEP and WRL model alignment

Open **Footprint Properties → 3D Models** in the Footprint Editor. Add a STEP or VRML (`.wrl`) file and enable its preview.

- **Path** can use `${KICAD9_3DMODEL_DIR}` for installed models or `${KIPRJMOD}` for shared project files. KiCad 8 uses `${KICAD8_3DMODEL_DIR}`.

- **Scale** defaults to unity. Compare lead pitch with pad pitch before adjusting position. A unit mismatch changes every span.

![Check pitch · Align pin 1 · Z offset](./assets/controls.svg)

- **Rotation** about X or Y corrects an upright or inverted body. Z rotation aligns the pin-one end in plan view.

- **Offset** in X and Y aligns leads to pads. Use a side view for Z seating height. These transforms leave copper and the footprint anchor unchanged.
