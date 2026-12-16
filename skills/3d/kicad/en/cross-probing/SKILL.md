---
name: kicad-cross-probing
title: "Cross-probing, net highlighting and navigation"
description: "Follow a signal between sheets, symbol pins and PCB copper in one project."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Cross-probing", "Highlight Net", "Net Navigator", "Search"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Net navigator"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#net_navigator"
  - title: "KiCad 9.0 · Schematic Editor · Cross-probing from the PCB"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#cross_probing_from_the_pcb"
  - title: "KiCad 9.0 · PCB Editor · Cross-probing from the schematic"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#cross_probing_from_the_schematic"
---

# Cross-probing, net highlighting and navigation

Open both editors from the **KiCad Project Manager**. In the Schematic Editor select a symbol or pin to locate the corresponding footprint or pad on the PCB.

- **Cross-probing** works in reverse from board to schematic. Configure selection synchronization, centering and zoom in editor preferences if the other view moves unexpectedly.

- **Highlight Net** with the backtick key over a wire or pad highlights the network in both editors. Click empty space with the tool to clear it.

![Symbol pin · Named net · Board pad](./assets/controls.svg)

- **View → Panels → Net Navigator** in the schematic lists the highlighted net’s occurrences. Select an entry to jump between sheets.

- **Search** with **⌘G** (**Ctrl+G** on Windows/Linux) finds named references and labels. A text match alone does not establish connectivity.
