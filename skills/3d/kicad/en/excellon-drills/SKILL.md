---
name: kicad-excellon-drills
title: "Excellon drill pairs, slots and maps"
description: "Align plated and non-plated drill data to the plot datum and preserve slot geometry."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Excellon", ".drl", "Drill Map", "NPTH"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Drill files"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#drill-files"
  - title: "KiCad 9.0 · PCB Editor · Board Statistics"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#board-statistics"
---

# Excellon drill pairs, slots and maps

Open **File → Fabrication Outputs → Drill Files (.drl)** in the PCB Editor or **Generate Drill Files** in Plot. Select **Excellon**.

- **PTH and NPTH** normally produce separate files. Merge only when requested. Check extra layer-pair files for blind and buried vias.

- **Origin, units and zeros** determine interpretation of coordinates. Match the Gerber origin and leave Y mirroring off for a standard unmirrored set.

![Plated · Unplated · Routed slot](./assets/controls.svg)

- **Oval holes** normally use routing commands. Select alternate drill mode only when the CAM importer expects that slot encoding.

- **Generate map** creates a visual drill key. Generate the drill files as well, then overlay them with copper and `Edge.Cuts` in GerbView.
