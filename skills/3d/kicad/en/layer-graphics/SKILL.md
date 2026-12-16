---
name: kicad-layer-graphics
title: "Bulk silkscreen and fabrication text edits"
description: "Change footprint fields and line weights by layer, reference pattern or selection."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Edit Text & Graphics Properties", "Silkscreen", "Layer Defaults", "Reference"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Bulk editing text and graphics"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#pcbnew-edit-text-and-graphics-properties"
  - title: "KiCad 9.0 · PCB Editor · Scope and Filters"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#scope_and_filters"
  - title: "KiCad 9.0 · PCB Editor · Action"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#action"
---

# Bulk silkscreen and fabrication text edits

In the PCB Editor open **Edit → Edit Text & Graphics Properties**. A scope selects types of objects and filters restrict which instances change.

- **Scope** separates reference fields, values, other footprint text, board graphics and dimensions. Enable only the target types.

- **Filters** intersect layer, parent reference or footprint library link and current selection. For front references use the reference scope and `F.SilkS` layer.

![Silkscreen · Reference filter · Stroke width](./assets/controls.svg)

- **Action** sets text height, width, stroke, orientation or visibility. The unchanged state on a three-state checkbox preserves mixed values.

- **Layer defaults** restore configured styles. Inspect the result around pad openings and rerun DRC for silk clearance and legibility.
