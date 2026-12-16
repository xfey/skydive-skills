---
name: autocad-purge-overkill
title: "Purge definitions and remove duplicate geometry"
description: "Separate unused records from coincident lines and overlapping segments."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Duplicate Objects", "PURGE", "PU", "OVERKILL"]
sources:
  - title: "AutoCAD · PURGE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-D68BA47B-A79D-4F58-9715-0569CC24BCEF.htm"
  - title: "AutoCAD · OVERKILL (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-44B9ECFC-752C-4CC5-9DA3-84DBF3B17CA6.htm"
  - title: "AutoCAD · About Purging Unreferenced Layers, Blocks, and Style Definitions"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-8411645E-618C-4081-8FE4-5E09B52BAEDF.htm"
  - title: "AutoCAD for Mac · OVERKILL (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-FC876AF0-1D18-4EA5-A595-A43AA41668AC.htm"
---

# Purge definitions and remove duplicate geometry

`PURGE` (`PU`) lists unused named items such as layers, blocks, linetypes and styles. Expand categories to purge individual entries.

- Windows **Find Non-Purgeable Items** explains remaining dependencies. Purging a parent block can release nested definitions. Enable nested purging or repeat.

- `OVERKILL` (Mac **Modify → Delete Duplicate Objects**) processes a geometry selection. Start with tolerance 0 for exact duplicates. A positive tolerance can merge nearby work.

![Duplicate / 2 → 1 · Partial overlap · End to end](./assets/controls.svg)

- **Ignore object property** determines whether layer, color or linetype differences matter. Leave Layer unchecked when coincident objects on distinct layers serve different purposes.

- Enable partial-overlap or end-to-end combining separately. Polyline optimization can remove redundant segments. Keep intentional breaks when endpoints carry meaning.
