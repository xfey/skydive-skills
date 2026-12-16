---
name: kicad-track-width-calculator
title: "Track width, temperature rise and voltage drop"
description: "Estimate copper width for a current and compare internal and external conductors."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Calculator Tools", "Track Width", "IPC-2221", "Temperature Rise", "Voltage Drop"]
sources:
  - title: "KiCad 9.0 · Calculator Tools · Track Width"
    url: "https://docs.kicad.org/9.0/en/pcb_calculator/pcb_calculator.html#track-width"
  - title: "KiCad 9.0 · PCB Editor · Net Classes"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#board-setup-net-classes"
---

# Track width, temperature rise and voltage drop

Open **Calculator Tools → Track Width** from the KiCad Project Manager. The calculation uses IPC-2221 relationships.

- **Current and temperature rise** set the thermal target. Enter allowable rise above ambient, in degrees, separately from conductor length.

- **Thickness** is copper thickness on the selected layer. Compare internal and external widths at the same thickness. Internal traces generally require more width.

![Trace width · Inner and outer · Voltage drop](./assets/controls.svg)

- **Resistance** scales as `ρL/(w × t)` for a uniform rectangular trace. Doubling length doubles voltage drop at fixed current. Loss is `I²R`.

- **Net Classes** in Board Setup accepts the chosen routing width manually. The calculator estimate does not account for every local neck or cooling condition.
