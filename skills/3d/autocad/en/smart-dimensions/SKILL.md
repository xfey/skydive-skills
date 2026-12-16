---
name: autocad-smart-dimensions
title: "Smart DIM previews and associative measurement"
description: "Infer dimension type from geometry and reconnect detached extension origins."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Associative Dimensions", "DIM", "DRE", "DIMASSOC", "DIMREASSOCIATE", "DIMALIGNED"]
sources:
  - title: "AutoCAD · DIM (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-45C1A271-9650-4927-858F-B3BDB19B3E6C.htm"
  - title: "AutoCAD · DIMASSOC (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-D77085A3-6E4C-4C18-AD70-21F54ED72492.htm"
  - title: "AutoCAD · DIMREASSOCIATE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-8CD54B4A-4BA6-40E8-819D-DDBC013114B8.htm"
  - title: "AutoCAD for Mac · DIM (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-45C1A271-9650-4927-858F-B3BDB19B3E6C.htm"
---

# Smart DIM previews and associative measurement

`DIM` at **Annotate → Dimensions → Dimension** (Mac **Dimension → Dimension**) previews a type as the pointer moves over an object.

- Pick a line or snap two extension line origins. Move above or beside the span for horizontal or vertical projection. Use `DIMALIGNED` for the true sloping length.

- Hover over an arc or circle for radial or diameter placement. Use **Angular** to select two edges and place the dimension arc in the desired sector.

![Horizontal / 80 · Vertical / 60 · Aligned / 100](./assets/controls.svg)

- `DIMASSOC` governs new dimensions. 2 links geometry, 1 creates a single unlinked dimension and 0 creates separate primitives.

- Keep `<>` in a text override to preserve the measured number, for example `<> mm`. Literal text can conceal later size changes.

- `DIMREASSOCIATE` (`DRE`) → select dimensions → snap each requested origin to its intended object. Changing `DIMASSOC` alone leaves older links unchanged.
