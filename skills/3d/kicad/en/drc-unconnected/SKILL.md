---
name: kicad-drc-unconnected
title: "DRC violations, unconnected items and parity"
description: "Distinguish layout violations from missing routes and schematic mismatches."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Design Rules Checker", "DRC", "Unconnected Items", "Schematic Parity"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Design rules checking"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#design-rule-checking"
  - title: "KiCad 9.0 · PCB Editor · DRC configuration"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#drc_configuration"
  - title: "KiCad 9.0 · PCB Editor · Schematic parity DRC checks"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#schematic_parity_drc_checks"
---

# DRC violations, unconnected items and parity

Open **Inspect → Design Rules Checker** in the PCB Editor. Enable zone refill and, when working in a project, schematic parity checking. Click **Run DRC**.

- **Violations** identify clearance, width, outline and other rule failures. Expand the entry and select either object to locate the failing geometry.

- **Unconnected Items** lists missing electrical paths even when the ratsnest is hidden. Inspect both endpoints, layer changes and filled copper.

![Rule limit · Missing route · Schematic parity](./assets/controls.svg)

- **Schematic Parity** compares footprints and net assignments with the schematic. Resolve the authoritative side before using **F8** to update the board.

- **Exclude this violation** records a single exception. Enable exclusions in the results to review or restore it. Rerun after edits before saving the report.
