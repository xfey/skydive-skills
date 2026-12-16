---
name: kicad-impedance-calculator
title: "Transmission line analysis and impedance synthesis"
description: "Solve impedance from a stackup or derive trace geometry from a target impedance."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Calculator Tools", "Transmission Lines", "Impedance", "Microstrip", "Synthesize"]
sources:
  - title: "KiCad 9.0 · Calculator Tools · TransLine"
    url: "https://docs.kicad.org/9.0/en/pcb_calculator/pcb_calculator.html#transline"
  - title: "KiCad 9.0 · PCB Editor · Configuring board stackup and physical parameters"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#board-setup-stackup"
---

# Transmission line analysis and impedance synthesis

Open **Calculator Tools → Transmission Lines**. Choose a model matching the reference planes, such as microstrip, stripline or coupled microstrip.

- **Substrate** uses the dielectric distance to the reference plane, relative permittivity and loss tangent. Match the frequency and copper thickness to the design.

- **Analyze** computes electrical values from physical dimensions. Increasing microstrip width with other inputs fixed normally lowers characteristic impedance.

![Microstrip · Stripline · Coupled lines](./assets/controls.svg)

- **Synthesize** solves for a selected physical dimension from target electrical values. Enter the impedance, select the unknown and analyze the result again after rounding.

- **Coupled lines** report odd and even modes. For a symmetric pair differential impedance is twice the odd-mode impedance. Transfer width and gap to the PCB net class.
