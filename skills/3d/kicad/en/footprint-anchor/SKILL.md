---
name: kicad-footprint-anchor
title: "Footprint creation, anchor and assembly attributes"
description: "Set a library origin and fabrication type that carry through to board placement and exports."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Footprint Editor", "New Footprint", "Footprint Wizard", "Footprint Anchor", "Mounting Type"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Creating a new footprint"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#creating_a_new_footprint"
  - title: "KiCad 9.0 · PCB Editor · Footprint attributes"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#footprint-attributes"
  - title: "KiCad 9.0 · PCB Editor · Footprint wizards"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#footprint-wizards"
---

# Footprint creation, anchor and assembly attributes

In the Footprint Editor choose a writable library and **File → New Footprint**. For a parameterized family use the **Footprint Wizard** toolbar button instead.

- **Wizard parameters** set pads, pitch and package dimensions. Inspect the preview and transfer the generated result into the editor for further changes.

- **⌘⇧N** (**Ctrl+Shift+N** on Windows/Linux) activates **Place the Footprint Anchor**. Click the intended origin. The magenta cross is the local zero used for positioning.

![Pad pattern · Local zero · Mounting type](./assets/controls.svg)

- **Footprint Properties** defines the library name and type. SMD, through-hole and unspecified types influence new pad defaults, statistics and placement filters.

- **Reference and Value** begin at the anchor. Position their fields on appropriate layers and save the footprint. Inspect pad-one coordinates relative to the origin before reuse.
