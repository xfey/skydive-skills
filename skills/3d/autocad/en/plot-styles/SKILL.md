---
name: autocad-plot-styles
title: "CTB, STB, screening and style conversion"
description: "Map indexed colors or names to printed weights and convert the drawing mode."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Screening", "CTB", "STB", "PSTYLEMODE", "CONVERTCTB", "CONVERTPSTYLES", "PAGESETUP", "PLOT"]
sources:
  - title: "AutoCAD · PSTYLEMODE (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-2D0D1C41-60E6-4FD0-AB63-28475EE82633.htm"
  - title: "AutoCAD · Table View and Form View Tabs (Plot Style Table Editor)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-EA164540-48C9-4C85-8EDB-55975D89F22A.htm"
  - title: "AutoCAD · CONVERTCTB (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-4386F6C6-CE6D-4C62-8EC3-E68B8738E537.htm"
  - title: "AutoCAD · CONVERTPSTYLES (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-3A68A211-1E6C-4A71-8503-62722A1155A6.htm"
  - title: "AutoCAD for Mac · About Plot Style Tables"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-2FD01085-DDD8-49D2-A910-E63EA45A7FED.htm"
---

# CTB, STB, screening and style conversion

`PSTYLEMODE` is read-only. 1 means color-dependent **CTB**, 0 named **STB**. In `PAGESETUP` or `PLOT` choose a matching table and enable **Plot with plot styles**.

- CTB uses AutoCAD Color Index entries 1–255. Choose indexed colors for predictable mapping. True Color can bypass an expected monochrome mapping.

- STB assigns named styles to layers or objects independently of color. **Normal** keeps object properties. ByLayer uses the layer’s named style.

![CTB / index · STB / name · Screening / 30–100](./assets/controls.svg)

- In **Plot Style Table Editor** set **Lineweight** explicitly or use object lineweight. **Screening** runs from 0 (white) to 100 (full intensity). Enable dithering for screening.

- On Windows `CONVERTCTB` creates an STB copy with a color mapping. Run `CONVERTPSTYLES` in the CTB drawing and select that converted table.

- Converting back detaches named styles. Reassign CTBs to layouts. Mac can plot with either table type. Use Windows for drawing-mode conversion.
