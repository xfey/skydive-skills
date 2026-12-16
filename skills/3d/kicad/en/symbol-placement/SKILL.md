---
name: kicad-symbol-placement
title: "Symbol placement, units and pin alignment"
description: "Pick a library symbol and place its connection points on the schematic grid."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Place Symbols", "Units", "Pin Grid", "A"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Placing symbols"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#placing-symbols"
  - title: "KiCad 9.0 · Schematic Editor · Editing symbol properties"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#editing-symbol-properties"
  - title: "KiCad 9.0 · Schematic Editor · Grids and snapping"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#snapping"
---

# Symbol placement, units and pin alignment

In the Schematic Editor press **A** for **Place → Place Symbols**. Filter by part name or keyword and expand a multi-unit entry to choose a unit.

- **Preview** the pin arrangement and footprint before accepting. A footprint filter narrows the choices but cannot verify the package pinout.

- **R** rotates the floating symbol. **X** and **Y** mirror it. Click to anchor it, then press **Esc** to leave placement.

![Unit A · Rotate 90° · Pin on grid](./assets/controls.svg)

- **50 mil** is the normal connection grid. Snap the exposed pin end to the wire endpoint. A symbol outline crossing a wire makes no joint.

- **E** opens properties. **U**, **V** and **F** edit reference, value and footprint directly. **G** drags attached wires when repositioning.
