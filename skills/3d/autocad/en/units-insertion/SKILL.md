---
name: autocad-units-insertion
title: "Drawing units and insertion factors"
description: "Separate numeric precision, angle conventions and automatic unit conversion."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Insertion Scale", "UNITS", "UN", "INSUNITS", "INSUNITSDEFSOURCE", "INSUNITSDEFTARGET", "SCALE"]
sources:
  - title: "AutoCAD · UNITS (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-1DAE2080-84E4-413E-BB4E-F5D2A96CB14A.htm"
  - title: "AutoCAD · INSUNITS (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-A58A87BB-482B-4042-A00A-EEF55A2B4FD8.htm"
  - title: "AutoCAD · About Block Units and Insertion Scale"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-6C46049D-8636-442D-8BAC-CF4FD515FDC0.htm"
  - title: "AutoCAD for Mac · UNITS (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-1DAE2080-84E4-413E-BB4E-F5D2A96CB14A.htm"
---

# Drawing units and insertion factors

`UNITS` (`UN`) opens **Drawing Units** (Mac **Format → Units**). Decide what one model unit represents before specifying lengths or insertion units.

- **Length → Type** controls readout. Architectural and Engineering assume inches. Decimal accepts a consistent unit of your choice.

- **Precision** rounds displayed coordinates. Changing it leaves stored lengths intact. Dimension styles carry their own display precision.

![Source / INSUNITS 6 · Host / INSUNITS 4](./assets/controls.svg)

- **Direction** sets the zero angle. The default is east along positive X. **Clockwise** reverses positive angular input.

- **Insertion scale** sets `INSUNITS` (0 unitless, 1 inches, 4 mm, 6 m). A metre source in a millimetre host gains a factor of 1000 before manual scaling.

- For unitless content check `INSUNITSDEFSOURCE` and `INSUNITSDEFTARGET`. Annotative blocks ignore `INSUNITS`. Use `SCALE` to resize existing geometry.
