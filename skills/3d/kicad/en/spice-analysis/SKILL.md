---
name: kicad-spice-analysis
title: "SPICE analysis tabs, probes and tuning"
description: "Run an analysis, plot node or branch signals and compare cursor readings while tuning values."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Simulator", "SPICE", "Probe Schematic", "Transient Analysis"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Running simulations"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#running_simulations"
  - title: "KiCad 9.0 · Schematic Editor · Plotted results"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#sim-plotted-results"
  - title: "KiCad 9.0 · Schematic Editor · Tuning components"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#tuning_components"
---

# SPICE analysis tabs, probes and tuning

Open **Inspect → Simulator** from an annotated schematic. Choose **Simulation → New Analysis Tab** with **⌘N** (**Ctrl+N** on Windows/Linux).

- **OP** solves the DC operating point. **DC** sweeps a source. **AC** needs a small-signal excitation and frequency range. **TRAN** takes a time step and final time.

- **R** runs the active tab. Press **P** and click a schematic wire for voltage or a supported device pin for current.

![Signal · Cursor interval · Tuned value](./assets/controls.svg)

- **Cursors** on plotted traces provide X and Y readings. Use the difference between two cursors to read a time interval or voltage change.

- **T** adds a tuning slider for a supported component. A workbook saves analysis settings. Export the current plot as CSV to keep numeric samples.
