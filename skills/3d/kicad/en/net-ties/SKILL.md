---
name: kicad-net-ties
title: "Net tie pad groups and copper bridges"
description: "Define a deliberate short inside a footprint while retaining separate net names."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Footprint Editor", "Net Ties", "Pad Groups", "Copper Bridge", "Footprint Checker"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Creating net ties"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#net-ties"
  - title: "KiCad 9.0 · PCB Editor · Clearance overrides and settings"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#clearance_overrides_and_settings"
  - title: "KiCad 9.0 · PCB Editor · Checking footprints"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#checking-footprints"
---

# Net tie pad groups and copper bridges

In **Footprint Properties → Clearance Overrides and Settings → Net Ties** define the allowed connections by pad number.

- **Separate pads** carry different numbers and correspond to separate schematic pins. Each side therefore retains its own net and class.

- **One row** lists a group such as `1,2`. Each pad can belong to only one group. Other groups must remain isolated.

![Separate nets · Allowed bridge · Isolated groups](./assets/controls.svg)

- **Copper** must physically join the pads. Overlap them or draw a copper shape within the footprint that touches both. The group entry alone creates no conductor.

- **Footprint Checker** reports missing or repeated pad numbers in groups. Board DRC still checks shorts outside the defined connection.
