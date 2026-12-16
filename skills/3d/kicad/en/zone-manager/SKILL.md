---
name: kicad-zone-manager
title: "Zone priority, layer previews and hatch fills"
description: "Resolve intersecting pours and compare actual fill patterns across copper layers."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Zone Manager", "Priority", "Hatched Fill", "Zone Preview"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Managing zones"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#managing_zones"
  - title: "KiCad 9.0 · PCB Editor · Working with zones"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#working-with-zones"
  - title: "KiCad 8.0 · PCB Editor · Working with zones"
    url: "https://docs.kicad.org/8.0/en/pcbnew/pcbnew.html#working-with-zones"
---

# Zone priority, layer previews and hatch fills

Open **Tools → Zone Manager** in the KiCad 9 PCB Editor. Identify each zone by name, net and layer in the upper list.

- **Priority** runs from top to bottom. Move a zone upward to fill it first. Lower-priority pours of other nets clear the occupied copper.

- **Layer tabs** preview a multilayer zone separately on each layer. Nearby tracks and pads can create different voids under the same boundary.

![Overlap · Higher priority · Hatched fill](./assets/controls.svg)

- **Fill type** chooses solid or hatched copper. Set hatch line width, gap and angle. Outline hatching only changes the editor boundary decoration.

- **Update Displayed Zones** refreshes the preview. Accept changes and press **B** on the board. In 8.0 edit each zone’s priority with **E**.
