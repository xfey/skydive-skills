---
name: autocad-offset-options
title: "Offset distance, through points and joins"
description: "Place parallel curves and control their destination layer and corner treatment."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Through", "OFFSET", "O", "OFFSETGAPTYPE"]
sources:
  - title: "AutoCAD · OFFSET (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-C0E4246D-C420-42BD-A6FC-8B1852EFD005.htm"
  - title: "AutoCAD · OFFSETGAPTYPE (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-EB2A74E1-E6C8-4690-9658-7F731AB7FD84.htm"
  - title: "AutoCAD for Mac · OFFSET (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-B2A33806-359B-4190-9EF8-B17BAC6F3094.htm"
---

# Offset distance, through points and joins

`OFFSET` (`O`) at **Home → Modify → Offset** (Mac **Modify → Offset**) accepts a distance or two points defining that distance.

- Select one object, then click on the desired side. A circle remains concentric. An inward offset can collapse tight arcs or narrow features.

- **Through** replaces fixed spacing. Pick the source, then snap to the point the new curve must pass through.

![Extend / 0 · Fillet / 1 · Chamfer / 2](./assets/controls.svg)

- **Multiple** repeats offsets, measuring each new distance from the last result. **Undo** removes the last offset without leaving the command.

- At the initial prompt choose **Layer → Source** or **Current**. **Erase → Yes** removes the input after offsetting.

- `OFFSETGAPTYPE` resolves polyline corner gaps with extended segments (0), a fillet of the offset radius (1) or a chamfer (2).
