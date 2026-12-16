---
name: kicad-via-calculator
title: "Via barrel resistance and parasitics"
description: "Relate finished hole diameter, plating and layer span to electrical and thermal estimates."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Calculator Tools", "Via Size", "Plating", "Resistance", "Inductance"]
sources:
  - title: "KiCad 9.0 · Calculator Tools · Via Size"
    url: "https://docs.kicad.org/9.0/en/pcb_calculator/pcb_calculator.html#via-size"
  - title: "KiCad 9.0 · PCB Editor · Editing track and via properties"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#track-and-via-properties"
---

# Via barrel resistance and parasitics

Open **Calculator Tools → Via Size**. Use the diagram to distinguish finished hole diameter D from plating thickness T.

- **Via length** is the modeled barrel length. Use the layer span from the physical stackup and enter plating resistivity with the units shown.

- **Pad and clearance hole diameters** describe the land and surrounding plane opening. The clearance opening must accommodate the pad and separation on both sides.

![Finished bore · Plated barrel · Plane opening](./assets/controls.svg)

- **Applied current** determines voltage drop and power loss. Compare estimated ampacity at the selected temperature rise with the intended current.

- **Relative permittivity**, impedance and pulse rise time inform the signal estimates. Compare capacitance, inductance and rise-time degradation while holding geometry constant.
