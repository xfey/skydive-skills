---
name: kicad-ratsnest
title: "Ratsnest visibility and net colors"
description: "Isolate unrouted connections by net, layer or footprint without losing their connectivity."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Ratsnest", "Net Colors", "Local Ratsnest", "Highlight Net"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Net and net class controls"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#net_and_net_class_controls"
  - title: "KiCad 9.0 · PCB Editor · Net highlighting"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#net-highlighting"
  - title: "KiCad 9.0 · PCB Editor · Left toolbar display controls"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#left_toolbar_display_controls"
---

# Ratsnest visibility and net colors

In **Appearance → Nets** in the PCB Editor use the visibility controls beside nets and classes. The left toolbar toggles the entire ratsnest.

- **All layers** includes hidden-layer endpoints. **Visible layers** restricts lines to visible objects, so a clear canvas may still have unrouted nets.

- **Local ratsnest** shows individual footprints when the global display is off. Click the same footprint again to hide its lines.

![All connections · Local ratsnest · Highlighted net](./assets/controls.svg)

- **Color swatches** set per-net or class colors. The display options can restrict color to ratsnest lines or extend it to tracks, pads, vias and fills.

- **Backtick** highlights the copper net under the cursor. Clear with **~** and use DRC’s unconnected list to distinguish hidden lines from completed routing.
