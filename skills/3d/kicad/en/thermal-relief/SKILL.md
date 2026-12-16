---
name: kicad-thermal-relief
title: "Thermal relief gap, spoke width and overrides"
description: "Choose how same-net pads join a copper fill and diagnose missing spokes."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Thermal Relief", "Spoke Width", "Relief Gap", "Pad Connection"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Working with zones"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#working-with-zones"
  - title: "KiCad 9.0 · PCB Editor · Connections tab"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#connections_tab"
  - title: "KiCad 9.0 · PCB Editor · Constraints"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#board-setup-constraints"
---

# Thermal relief gap, spoke width and overrides

Select a zone boundary, press **E** and locate the pad connection setting. Press **B** after edits to regenerate the actual copper.

- **Solid** merges the pad into the pour. **Thermal reliefs** leave an insulating gap crossed by copper spokes. The PTH-only option restricts reliefs to plated holes.

- **Gap** determines the separation around the pad. **Spoke width** determines each bridge’s width. Nearby clearances can trim or remove a spoke.

![Solid · Four spokes · Missing spokes](./assets/controls.svg)

- **Pad Properties → Connections** can override footprint and zone settings. In 9.0 blank gap or width inherits. In 8.0 zero meant inheritance.

- **DRC** counts connected spokes against the minimum in Board Setup. Inspect narrow passages and pad-specific overrides before changing the board-wide minimum.
