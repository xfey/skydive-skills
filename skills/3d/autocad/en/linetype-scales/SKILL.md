---
name: autocad-linetype-scales
title: "Linetype scales across model and paper"
description: "Diagnose continuous-looking dashes and normalize patterns across viewport scales."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Linetype Scale", "LTSCALE", "LT", "LTS", "REA", "CELTSCALE", "MSLTSCALE", "PSLTSCALE", "LINETYPE", "REGENALL"]
sources:
  - title: "AutoCAD · LTSCALE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-47B3793A-37BF-45FC-94CB-670433ADD366.htm"
  - title: "AutoCAD · CELTSCALE (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-ECE175AB-AB7B-4DEC-9CEC-D5D67AF9310B.htm"
  - title: "AutoCAD · MSLTSCALE (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-023B046C-56EA-463C-A867-DF713666A69E.htm"
  - title: "AutoCAD · PSLTSCALE (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-23EA4D64-AE7D-41E5-A8D0-20F060313D62.htm"
  - title: "AutoCAD for Mac · LINETYPE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-1D3817A0-C5C7-4D52-99A9-F0922F09D4CD.htm"
---

# Linetype scales across model and paper

`LINETYPE` (`LT`) → **Load** imports a pattern (Mac **Format → Linetype**). Assign it to a layer and use ByLayer or assign it directly to objects.

- `LTSCALE` (`LTS`) multiplies pattern lengths drawing-wide. A smaller value fits more repeats on a short segment.

- `CELTSCALE` initializes the object factor for new objects. Change **Linetype scale** in Properties for existing objects. Global 0.5 × object 2 gives 1.

![Factor / 0.5 · Factor / 1 · Factor / 2](./assets/controls.svg)

- `MSLTSCALE=1` uses the current annotation scale on the Model tab. Zero leaves that extra scaling off.

- `PSLTSCALE=1` normalizes dash lengths in paper units across layout viewports. Zero lets viewport magnification change their printed size.

- Run `REGENALL` (`REA`) after changing scales or viewport zoom. Each layout can store its own `PSLTSCALE`.
