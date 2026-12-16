---
name: kicad-sheet-pins
title: "Reusable sheets and sheet pin synchronization"
description: "Connect child labels to parent pins while keeping file reuse distinct from instance identity."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Hierarchical Sheet", "Sheet Pin", "Sync Sheet Pins", "Subsheet"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Adding sheets to a design"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#drawing-hierarchical-sheets"
  - title: "KiCad 9.0 · Schematic Editor · Hierarchical sheet pins"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#hierarchical-sheet-pins"
  - title: "KiCad 9.0 · Schematic Editor · Syncing sheet pins"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#syncing-sheet-pins"
  - title: "KiCad 8.0 · Schematic Editor · Hierarchical sheet pins"
    url: "https://docs.kicad.org/8.0/en/eeschema/eeschema.html#hierarchical-sheet-pins"
---

# Reusable sheets and sheet pin synchronization

Press **S** in the Schematic Editor for **Place → Draw Hierarchical Sheets**. Click opposite corners and set the sheet name and schematic filename.

- **Filename** selects the shared circuit. Reusing the file under different sheet names creates distinct paths and references. Editing the child circuit affects every instance.

- **H** inside the child creates a hierarchical label. Return to the parent and right-click the sheet symbol for **Sync Sheet Pins**.

![Child label · Matching pin · Two instances](./assets/controls.svg)

- **Add Sheet Pins** creates pins from unmatched labels. Place each on the symbol edge and wire it. The reverse action creates missing labels from pins.

- **KiCad 9** applies synchronization edits immediately. Use Undo to reverse them. In **8.0**, import sheet pins from the child and clean up unused pins separately.
