---
name: kicad-regulator-calculator
title: "Regulator feedback resistors and output voltage"
description: "Solve for a divider resistor or recompute output after choosing preferred values."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Calculator Tools", "Regulators", "Feedback Divider", "Vref", "Iadj"]
sources:
  - title: "KiCad 9.0 · Calculator Tools · Regulators"
    url: "https://docs.kicad.org/9.0/en/pcb_calculator/pcb_calculator.html#regulators"
  - title: "KiCad 9.0 · Calculator Tools · E-Series"
    url: "https://docs.kicad.org/9.0/en/pcb_calculator/pcb_calculator.html#e-series"
---

# Regulator feedback resistors and output voltage

Open **Calculator Tools → Regulators**. Choose **Standard Type** or **3 Terminal Type** and read the R1 and R2 positions in the displayed circuit.

- **Standard Type** places R1 above the feedback node and R2 below it. The ideal result is `Vout = Vref × (1 + R1/R2)`.

- **3 Terminal Type** includes the adjust-pin current. Enter Iadj in the indicated units and follow the formula displayed for this topology.

![Feedback tap · Select unknown · Output voltage](./assets/controls.svg)

- **Radio buttons** select the unknown among R1, R2 and Vout. Enter Vref and the other two values, then press **Calculate**.

- **Preferred values** change the ratio. Substitute available resistor values, select Vout as the unknown and recalculate the nominal output.
