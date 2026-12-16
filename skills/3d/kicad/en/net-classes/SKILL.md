---
name: kicad-net-classes
title: "Board constraints, net classes and routing sizes"
description: "Separate hard manufacturing limits from default routing dimensions and toolbar choices."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Net Classes", "Constraints", "Pre-defined Sizes", "Track Width"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Constraints"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#board-setup-constraints"
  - title: "KiCad 9.0 · PCB Editor · Pre-defined Sizes"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#board-setup-pre-defined-sizes"
  - title: "KiCad 9.0 · PCB Editor · Net Classes"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#board-setup-net-classes"
  - title: "KiCad 8.0 · PCB Editor · Net Classes"
    url: "https://docs.kicad.org/8.0/en/pcbnew/pcbnew.html#board-setup-net-classes"
---

# Board constraints, net classes and routing sizes

In the PCB Editor open **File → Board Setup → Design Rules**. Start with **Constraints** for minimum clearance, track width, hole size and annular ring.

- **Minimums** set board-wide limits. A smaller net class value cannot relax them. Clearance between nets normally uses the larger applicable clearance.

- **Net Classes** supplies clearance, width, via dimensions and differential pair geometry. Match names with patterns such as `CLK*` and inspect the matched nets.

![Clearance · Width default · Via size](./assets/controls.svg)

- **KiCad 9** resolves each populated property from the highest-priority matching class and falls back to Default. KiCad 8 assigns one class per net.

- **Pre-defined Sizes** populates toolbar choices. Net class width is a routing default. Use a custom `track_width` constraint to make a width range enforceable.
