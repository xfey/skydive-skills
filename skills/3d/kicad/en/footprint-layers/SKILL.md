---
name: kicad-footprint-layers
title: "Courtyard, fabrication and silkscreen graphics"
description: "Separate placement clearance, body dimensions and printed markings in a footprint."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Footprint Editor", "Courtyard", "F.Fab", "Silkscreen", "Footprint Checker"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Footprint graphics and text"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#fp-graphical-objects"
  - title: "KiCad 9.0 · PCB Editor · Checking footprints"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#checking-footprints"
  - title: "KiCad 9.0 · PCB Editor · Board layers"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#board_layers"
---

# Courtyard, fabrication and silkscreen graphics

In the Footprint Editor select the active layer in **Appearance** before drawing lines, rectangles or arcs. Use **E** to correct the layer and stroke of an existing shape.

- **F.CrtYd** encloses the placement envelope, including protrusions and required assembly space. Join endpoints into a closed outline for courtyard checks.

- **F.Fab** describes the physical body and orientation. Add a chamfer or pin-one mark and a reference field for assembly drawings.

![Courtyard · Body outline · Printed marks](./assets/controls.svg)

- **F.SilkS** carries printed artwork. Break lines around exposed pads and keep the orientation mark visible after assembly.

- **Footprint Checker** catches malformed courtyards. On the PCB use **F** to flip the footprint and its paired front/back layers together.
