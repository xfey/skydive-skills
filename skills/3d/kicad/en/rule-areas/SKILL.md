---
name: kicad-rule-areas
title: "Layer-specific keepouts and named rule areas"
description: "Block selected object types or scope a custom constraint to a polygon."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Keepout", "Rule Area", "intersectsArea", "Copper Pours"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Rule areas (keepouts)"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#pcb-rule-areas"
  - title: "KiCad 9.0 · PCB Editor · Expression functions"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#expression_functions"
  - title: "KiCad 9.0 · PCB Editor · Working with zones"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#working-with-zones"
---

# Layer-specific keepouts and named rule areas

In the PCB Editor use **Place → Draw Rule Areas**, **⌘⇧K** (**Ctrl+Shift+K** on Windows/Linux). The first corner opens the properties dialog.

- **Layers** restrict the effect. An area on F.Cu alone leaves bottom-layer routing available. Enable every affected layer for a through-stack restriction.

- **Keepouts** independently prohibit tracks, vias, pads, footprints or copper pours. A via-only restriction still allows tracks to pass.

![No tracks · No vias · No pour](./assets/controls.svg)

- **Name** lets a custom rule test `A.intersectsArea('LIMIT')` for a region named `LIMIT`. Leave unrelated prohibitions clear when only a local size limit is needed.

- **B** rebuilds zone copper around restricted areas. A cutout in a single zone affects only that zone. Run DRC to locate existing prohibited items.
