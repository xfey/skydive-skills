---
name: kicad-custom-pads
title: "Custom pad primitives and anchor placement"
description: "Combine copper shapes into a single pad and control where tracks attach."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Footprint Editor", "Custom Pad", "Pad Edit Mode", "Anchor", "Graphic Shapes"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Custom pad shapes"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#custom-pad-shapes"
  - title: "KiCad 9.0 · PCB Editor · Pad properties"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#footprint-pad-properties"
---

# Custom pad primitives and anchor placement

In the Footprint Editor position a base pad where the router should snap. Select it and press **⌘E** (**Ctrl+E** on Windows/Linux) to edit it as graphic shapes.

- **Anchor** retains the base pad number, type and hole. Moving the base within the compound shape changes the routing target.

- **Overlapping primitives** must form one contiguous region on the editing copper layer. Disconnected shapes remain separate when editing ends.

![Base pad · Copper primitives · Combined pad](./assets/controls.svg)

- **Finish Pad Edit** with the same shortcut. Additional pads stay independent. Overlapping pads with the same number can provide extra snapping points.

- **Thermal relief templates** on line primitives specify spoke locations. Once present, they replace automatic spoke placement while width and gap remain configurable.
