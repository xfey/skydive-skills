---
name: kicad-pin-table
title: "Pin Table grouping and alternate functions"
description: "Bulk-edit pin types and names while keeping package numbering stable."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Symbol Editor", "Pin Table", "Electrical Type", "Alternate Pin Functions", "Symbol Checker"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Pin Table"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#pin-table"
  - title: "KiCad 9.0 · Schematic Editor · Pin Properties"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#pin_properties"
  - title: "KiCad 9.0 · Schematic Editor · Alternate Pin Function Definitions"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#alternate-pin-definitions"
---

# Pin Table grouping and alternate functions

Use **P** in the Symbol Editor to draw a pin, then open **Pin Table** on the top toolbar. Right-click a column header to expose hidden properties.

- **Number** maps to the footprint pad. **Name** describes the signal. Electrical type drives ERC even when two pins share a graphic style.

- **Group by name** edits common properties together. For a subset, select rows and use **Group Selected**. Filter by unit to isolate one section.

![Pin endpoints · Pin Table · Shared property](./assets/controls.svg)

- **Alternate functions** in pin properties give one numbered terminal multiple names, types and styles. Set the active function in schematic symbol properties.

- **Symbol Checker** flags duplicate numbers and off-grid pins. Align connection ends to the 50 mil grid so placed wires can snap to them.
