---
name: kicad-annotation
title: "Reference annotation scope and numbering"
description: "Assign unique designators while retaining existing board references."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Annotate Schematic", "Reference Designators", "Auto-annotation", "Numbering"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Reference Designators and Symbol Annotation"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#reference-designators-and-symbol-annotation"
  - title: "KiCad 9.0 · Schematic Editor · Auto-annotation"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#auto_annotation"
  - title: "KiCad 9.0 · Schematic Editor · Annotation tool"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#annotation-tool"
---

# Reference annotation scope and numbering

In the Schematic Editor open **Tools → Annotate Schematic**. A question mark in `R?` marks an unassigned reference.

- **Scope** limits changes to the selection, current sheet or entire schematic. Include subsheets to extend a sheet pass through its descendants.

- **Keep existing** fills missing numbers. Resetting existing references allows renumbering, including parts already placed on the PCB.

![Unassigned · X then Y · Unique references](./assets/controls.svg)

- **Order** sorts by X or Y position. The left toolbar toggles auto-annotation for newly placed symbols. The starting number option can reserve ranges per sheet. Sheet 3 with a ×100 offset starts at 301.

- **Annotate** applies the pass. Units of one package share a number with different suffixes. Use **F8** to propagate reference changes by unique identifier.
