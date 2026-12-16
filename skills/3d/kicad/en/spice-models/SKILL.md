---
name: kicad-spice-models
title: "SPICE model selection and pin mapping"
description: "Bind a built-in or external simulation model and map the symbol to its terminal order."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "SPICE", "Simulation Model", "Pin Assignments", "ngspice"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Assigning models"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#simulation-model-editor"
  - title: "KiCad 9.0 · Schematic Editor · External models"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#sim-library"
  - title: "KiCad 9.0 · Schematic Editor · Pin Assignment"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#simulation-pin-assignment"
---

# SPICE model selection and pin mapping

Select a schematic symbol, press **E** and open **Simulation Model**. The model editor controls what KiCad writes to the simulator netlist.

- **Built-in SPICE model** exposes device parameters directly. Simple passive symbols may infer their model from the reference and value.

- **SPICE model from file** loads a model library. Choose the correct model or subcircuit name when a file contains several definitions.

![Symbol · Pin order · SPICE model](./assets/controls.svg)

- **Pin Assignments** maps symbol numbers to model terminals. Read the `.SUBCKT` declaration in order, even when pin numbers look consecutive.

- **Inspect → Simulator** can display the SPICE netlist. Check the node order and reference node `0`. In raw SPICE notation `m` means milli and `Meg` means mega.
