---
name: kicad-footprint-assignment
title: "Footprint assignment filters and equivalence files"
description: "Match symbols with library footprints by package, pad count and reusable value mappings."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Assign Footprints", "Footprint Filters", "Pin Count", ".equ"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Footprint Assignment Tool Overview"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#footprint_assignment_tool_overview"
  - title: "KiCad 9.0 · Schematic Editor · Filtering the Footprint List"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#filtering-the-footprint-list"
  - title: "KiCad 9.0 · Schematic Editor · Automatically Assigning Footprints with the Footprint Assignment Tool"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#automatically-associating-footprints-to-components"
---

# Footprint assignment filters and equivalence files

Choose **Tools → Assign Footprints** in the Schematic Editor. Libraries appear on the left, symbols in the center and candidate footprints on the right.

- **Filters** intersect the selected library, symbol footprint patterns and pin count. When the list empties, read the active filters below it and relax one at a time.

- **Preview** exposes pitch, pad numbers and orientation. Compare numbered pins with pads, especially exposed center pads and alternate package variants.

![Symbol pins · Filters · Footprint pads](./assets/controls.svg)

- **Double-click** the candidate to assign its `Library:Footprint` identifier. A multi-selection applies the same footprint to several symbols.

- **Automatically Assign Footprints** reads `.equ` mappings between symbol values and footprints. Resolve remaining blank rows, save to the schematic and use **F8**.
