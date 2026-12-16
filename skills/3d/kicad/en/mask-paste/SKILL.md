---
name: kicad-mask-paste
title: "Mask expansion and stencil aperture offsets"
description: "Calculate opening sizes and distinguish inherited clearance from an explicit zero."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Footprint Editor", "Solder Mask", "Solder Paste", "Clearance Overrides", "Stencil"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Clearance Overrides tab"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#clearance_overrides_tab"
  - title: "KiCad 9.0 · PCB Editor · Clearance overrides and settings"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#clearance_overrides_and_settings"
  - title: "KiCad 9.0 · PCB Editor · Configuring board stackup and physical parameters"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#board-setup-stackup"
---

# Mask expansion and stencil aperture offsets

Press **E** on a footprint pad and open **Clearance Overrides**. Compare these settings with **Board Setup → Solder Mask/Paste**.

- **Mask expansion** grows the opening on each edge. A 1.00 mm pad with 0.05 mm expansion produces a 1.10 mm opening before any mask web merging.

- **Paste** combines absolute and relative adjustments. A negative adjustment shrinks the stencil aperture. Check both axes on a rectangular pad.

![Copper land · Larger mask opening · Reduced paste](./assets/controls.svg)

- **Layer membership** determines whether an opening exists at all. A pad without `F.Paste` contributes no front paste aperture of its own.

- **Pad clearance** to other nets is a separate control. In 9.0 blank inherits and zero is explicit. In 8.0 zero inherited the parent clearance.
