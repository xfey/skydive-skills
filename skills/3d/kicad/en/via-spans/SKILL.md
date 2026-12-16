---
name: kicad-via-spans
title: "Through, blind, buried and microvia spans"
description: "Select a layer transition and control its drill and annular dimensions."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Through Via", "Blind Via", "Buried Via", "Microvia"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Placing vias"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#placing-vias"
  - title: "KiCad 9.0 · PCB Editor · Layer Pairs"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#layer_pairs"
  - title: "KiCad 9.0 · PCB Editor · Editing track and via properties"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#track-and-via-properties"
---

# Through, blind, buried and microvia spans

While routing with **X**, press **V** to preview a through via to the other active layer in **Route → Set Layer Pair**. Click to fix it and continue routing.

- **Through vias** span the full stack even when the track ends on an inner layer. Choose the toolbar via size or use the net class setting.

- **⌥⇧V** (**Alt+Shift+V** on Windows/Linux) places a blind or buried via. One external endpoint makes it blind. Two internal endpoints make it buried.

![Through · Blind · Buried](./assets/controls.svg)

- **⌘V** (**Ctrl+V** on Windows/Linux) during routing requests a microvia. Choose a supported build-up layer pair and check the microvia diameter and drill limits.

- **E** on the via exposes type and start/end layers. Confirm actual layer span and annular ring against the fabricator’s stackup before drill export.
