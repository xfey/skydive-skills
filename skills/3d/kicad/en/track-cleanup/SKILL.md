---
name: kicad-track-cleanup
title: "Track cleanup and unused annular rings"
description: "Remove dangling segments, redundant vias and unused copper rings under separate controls."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Cleanup Tracks & Vias", "Dangling Tracks", "Remove Unused Pads"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Cleaning up tracks and vias"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#cleaning-up-tracks-and-vias"
  - title: "KiCad 9.0 · PCB Editor · Removing unused pads"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#removing-unused-pads"
  - title: "KiCad 9.0 · PCB Editor · Length tuning pitfalls and tips"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#length_tuning_pitfalls_and_tips"
---

# Track cleanup and unused annular rings

In the PCB Editor open **Tools → Cleanup Tracks & Vias**. Filter by selection, layer, net or class to limit the proposed edits.

- **Merge co-linear tracks** simplifies straight runs. Removing dangling ends can restore a point-to-point topology for length tuning but also removes intentional unfinished escapes.

- **Redundant vias** include duplicates over holes. Deleting vias connected on only one layer is separate. Refill zones before evaluating these connections.

![Dangling end · Merged segments · Unused rings](./assets/controls.svg)

- **Review** the proposed changes before applying them. Recheck any remaining shorts in DRC instead of assuming which track should disappear.

- **Tools → Remove Unused Pads** controls annular rings on unconnected layers of vias and plated pads. Restore all layers in the same dialog to reverse that choice.
