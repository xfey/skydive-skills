---
name: kicad-net-inspector
title: "Net Inspector totals and route lengths"
description: "Compare track, via and branch contributions to reported length."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Net Inspector", "Track Length", "Via Length", "Net Groups"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Net inspector"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#net-inspector"
  - title: "KiCad 9.0 · PCB Editor · Grouping nets"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#grouping_nets"
  - title: "KiCad 9.0 · PCB Editor · Differences between Net Inspector and Length Tuner"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#differences_between_net_inspector_and_length_tuner"
---

# Net Inspector totals and route lengths

Open **View → Panels → Net Inspector** in the PCB Editor. Select a net row to relate its statistics to the highlighted copper.

- **Columns** separate pad and via counts from track, via and total lengths. Sort by clicking a heading to find long nets or unexpected vias.

- **Grouping** by net class collects related nets. A custom name pattern can isolate a bus family without changing any class assignments.

![Branch sum · Via span · Length report](./assets/controls.svg)

- **Total length** includes branches and effective layer-to-layer via heights. The tuner follows a point-to-point path and can stop at a branch, so readings can differ.

- **Save Net Inspector Report** writes CSV with all columns and nets, including hidden columns and filtered rows.
