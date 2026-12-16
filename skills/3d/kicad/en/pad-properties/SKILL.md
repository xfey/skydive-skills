---
name: kicad-pad-properties
title: "SMD, plated and non-plated pad stacks"
description: "Match pad type, copper layers, drill geometry and electrical numbering."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Footprint Editor", "Pad Properties", "SMD", "THT", "NPTH"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Pad properties"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#footprint-pad-properties"
  - title: "KiCad 9.0 · PCB Editor · General tab"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#general_tab"
  - title: "KiCad 9.0 · PCB Editor · Connections tab"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#connections_tab"
---

# SMD, plated and non-plated pad stacks

In the Footprint Editor place a pad with the right toolbar. Press **E** over it for **Pad Properties**. Choose the type before sizing the copper.

- **SMD** normally uses one outer copper layer and corresponding mask and paste layers. Pad number links to the symbol pin. There is no drilled hole.

- **Through-hole** pads carry plated holes. For concentric round geometry the annular ring is `(pad diameter − drill diameter) / 2`. Oval holes have two dimensions.

![SMD · Plated hole · Mechanical hole](./assets/controls.svg)

- **NPTH, Mechanical** defines an unplated hole without an electrical pad number. Set the hole or slot dimensions independently of mask exposure.

- **Padstack mode** in 9.0 can split front, inner and back copper geometry or customize individual layers. Review the edit layer before changing dimensions.
