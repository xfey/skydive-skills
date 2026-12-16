---
name: kicad-repeat-layout
title: "Repeating multichannel placement and routing"
description: "Map a routed reference channel to equivalent repeated circuits in KiCad 9."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Multi-Channel", "Placement Rule Areas", "Repeat Layout", "Component Classes"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Multichannel layout"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#multichannel"
  - title: "KiCad 9.0 · PCB Editor · Multichannel design procedure: schematic"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#multichannel-schematic"
  - title: "KiCad 9.0 · PCB Editor · Multichannel design procedure: board"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#multichannel_design_procedure_board"
---

# Repeating multichannel placement and routing

In the PCB Editor choose **Tools → Multi-Channel → Generate Placement Rule Areas**. Identify channels by repeated hierarchical sheets or component classes.

- **Placement** binds each area to its channel. Give areas distinct names and clear unintended keepouts. Include the layers that must be copied on both ends.

- **Reference area** contains the manually placed, routed channel. Keep corresponding components and their local connectivity consistent across targets.

![Reference · Matching items · Repeated layout](./assets/controls.svg)

- **Tools → Multi-Channel → Repeat Layout** selects the reference and compatible target areas. Choose whether to copy placement, routing and other objects.

- **Layer intersection** limits copied items. Refill with **B** and inspect boundary connections after placement. KiCad 8 lacks this integrated repeat command.
