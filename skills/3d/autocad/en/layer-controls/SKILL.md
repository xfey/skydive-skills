---
name: autocad-layer-controls
title: "Layer visibility, locking and plotting"
description: "Separate display, regeneration, editing and output controls."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Layer Properties Manager", "LAYER", "LA", "LAYLOCKFADECTL"]
sources:
  - title: "AutoCAD · LAYER (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-9123091A-2DCB-4DE8-983C-F7CA38FA67BE.htm"
  - title: "AutoCAD · Layer Properties Manager"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-B297EBD9-D68C-47E1-87CE-1B3798496599.htm"
  - title: "AutoCAD · About Layers"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-6B3E3B5D-3AE2-4162-A5FE-CFE42AB0743B.htm"
  - title: "AutoCAD for Mac · LAYER (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-9123091A-2DCB-4DE8-983C-F7CA38FA67BE.htm"
---

# Layer visibility, locking and plotting

`LAYER` (`LA`) opens **Home → Layers → Layer Properties** on Windows. Mac **Format → Layers** (**⌘4**) opens the Layers palette.

- **New Layer** inherits the selected row’s properties. Name it, set color, linetype and lineweight, then **Set Current** for new geometry.

- **Off** hides a layer and suppresses plotting. Use the lightbulb for frequent toggles. The layer still participates in regeneration.

![Edit / Plot · Locked / Plot · Visible / No Plot](./assets/controls.svg)

- **Freeze** excludes display, plotting and regeneration. Thawing may trigger regeneration. Switch current layers before freezing the current one.

- **Lock** preserves visibility and object snaps but prevents edits. `LAYLOCKFADECTL` adjusts screen fading independently of plotted darkness.

- Disable **Plot** to keep a visible construction layer off paper. Turning Plot on cannot reveal an off or frozen layer.
