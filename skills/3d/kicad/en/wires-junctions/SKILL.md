---
name: kicad-wires-junctions
title: "Wire posture, branches and junctions"
description: "Distinguish a connected branch from a crossing and reshape wires without losing their endpoints."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Draw Wires", "Junction", "Wire Posture", "W"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Drawing and editing wires"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#drawing-and-editing-wires"
  - title: "KiCad 9.0 · Schematic Editor · Wire Junctions"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#wire-junctions"
  - title: "KiCad 9.0 · Schematic Editor · Moving symbols"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#moving-symbols"
---

# Wire posture, branches and junctions

In the Schematic Editor press **W** over a pin or wire for **Place → Draw Wires**. Click to fix bends and finish on the destination pin.

- **/** switches which leg comes first in a constrained bend. Double-click to leave a free end. **Esc** cancels the unfinished preview.

- **T branches** receive a junction automatically when the new wire ends on an existing wire. A plain four-way crossing keeps the nets separate.

![Crossing · Branch · Joined crossing](./assets/controls.svg)

- **J** places an explicit junction at a crossing. Highlight either wire with the backtick key to see the resulting network.

- **G** drags a segment with its neighbors. **M** moves only the selection. Graphic lines drawn with **I** carry no signal.
