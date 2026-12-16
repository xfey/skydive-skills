---
name: kicad-back-annotation
title: "Board-based reannotation and schematic updates"
description: "Renumber footprints by physical location and transfer selected changes back to symbols."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Geographical Reannotate", "Update Schematic from PCB", "Back Annotation"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Geographical re-annotation"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#geographical-re-annotation"
  - title: "KiCad 9.0 · PCB Editor · Update Schematic from PCB (back annotation)"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#back-annotation"
  - title: "KiCad 9.0 · Schematic Editor · Options"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#options_2"
---

# Board-based reannotation and schematic updates

In the PCB Editor use **Tools → Geographical Reannotate** to order references by footprint position. Inspect the proposed changes for both board sides.

- **Sort direction** sets the sweep along rows or columns. The coordinate grid groups nearly aligned components into the same pass.

- **Exclusions** preserve references outside the intended scope. Set the starting numbers and apply the new board references.

![Physical order · PCB references · Symbol update](./assets/controls.svg)

- **Tools → Update Schematic from PCB** offers reference, footprint, value and other field transfers. Enable only the categories to carry back.

- **Identifier matching** preserves the association through renumbering. Leave reference-based relinking off and inspect the change list before **Update Schematic**.
