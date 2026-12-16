---
name: autocad-dimension-chains
title: "Continued dimensions, baselines and breaks"
description: "Share an origin or chain segments and regularize line spacing and crossings."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Baseline Spacing", "DIMCONTINUE", "DCO", "DBA", "DIMBASELINE", "DIMSPACE", "DIMBREAK", "DIMDLI"]
sources:
  - title: "AutoCAD · DIMCONTINUE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-27CF5248-EECB-4F5E-9A25-39ED399EA1EC.htm"
  - title: "AutoCAD · DIMBASELINE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-19EA3161-D4A0-4280-9707-0A003C5B8A90.htm"
  - title: "AutoCAD · DIMSPACE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-18DF8B02-3E43-4531-ACE0-75FA7161F209.htm"
  - title: "AutoCAD · DIMBREAK (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-926915C5-C398-46C6-A5D8-16F0D5791760.htm"
  - title: "AutoCAD for Mac · DIMCONTINUE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-27CF5248-EECB-4F5E-9A25-39ED399EA1EC.htm"
---

# Continued dimensions, baselines and breaks

`DIMCONTINUE` (`DCO`, Mac **Dimension → Continue**) extends the last compatible dimension from its second extension line. Snap each subsequent origin.

- Use **Select** to pick another starting dimension near the extension line to continue. **Undo** removes a step. Press **Enter** twice to finish.

- `DIMBASELINE` (`DBA`) measures from a shared origin. **DIMSTYLE → Lines → Baseline spacing** (`DIMDLI`) sets the incremental offset.

![Continue / intervals · Baseline / totals · Break / crossing](./assets/controls.svg)

- `DIMSPACE` takes a base dimension then parallel linear dimensions or angular dimensions with a common vertex. Enter spacing, **Auto** or 0 to align.

- `DIMBREAK` → pick dimension → **Auto** inserts updating gaps at crossings. **Manual** takes two points for a fixed break. **Remove** restores the lines.
