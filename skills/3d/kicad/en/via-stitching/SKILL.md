---
name: kicad-via-stitching
title: "Free vias, stitching arrays and net ownership"
description: "Connect copper fills on several layers and keep stitching vias on the intended net."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Free Via", "Via Stitching", "Via Fence", "Create Array"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Placing free vias"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#placing-free-vias"
  - title: "KiCad 9.0 · PCB Editor · Editing track and via properties"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#track-and-via-properties"
  - title: "KiCad 9.0 · PCB Editor · Arrays"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#creating-arrays"
---

# Free vias, stitching arrays and net ownership

Use **Place → Place Vias** in the PCB Editor, **⌘⇧X** (**Ctrl+Shift+X** on Windows/Linux). This starts a free-standing via without drawing a track.

- **Click on copper** to pick up the net. A via dropped on a track becomes a joint and drags connected segments with it.

- **E** shows the assigned net. Free vias start with automatic net updating disabled, which preserves a manual assignment through zone changes.

![Free via · Stitching row · Layer connection](./assets/controls.svg)

- **Create Array** with **⌘T** (**Ctrl+T** on Windows/Linux) repeats the via at a chosen pitch. Use one row for a fence or a rectangular pattern for an area.

- **B** refills zones. Inspect each connected copper layer for thermal gaps or isolated islands. Vias with copper on only one layer provide no interlayer connection.
