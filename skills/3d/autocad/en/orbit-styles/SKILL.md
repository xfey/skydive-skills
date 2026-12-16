---
name: autocad-orbit-styles
title: "Constrained orbit, ViewCube and visual styles"
description: "Navigate a 3D model and change edge visibility in one viewport."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["ViewCube", "3DORBIT", "ORBIT", "CUBE", "VS", "VSCURRENT", "NAVVCUBE", "UCS"]
sources:
  - title: "AutoCAD · 3DORBIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-85CE824C-0AF4-4890-8487-ADBC92BF08F1.htm"
  - title: "AutoCAD · VSCURRENT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-7990D01B-F913-497A-8623-631646AF135B.htm"
  - title: "AutoCAD · About the ViewCube"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-E6D3896C-AF39-4F5C-A57C-CACE2A1117F9.htm"
  - title: "AutoCAD for Mac · NAVVCUBE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-3889B35C-790A-4C95-9DF2-174CB956D227.htm"
  - title: "AutoCAD for Mac · 3DORBIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-85CE824C-0AF4-4890-8487-ADBC92BF08F1.htm"
---

# Constrained orbit, ViewCube and visual styles

`3DORBIT` (`ORBIT`, Mac **View → Orbit → Constrained Orbit**) rotates the view. Hold **Shift** and drag with the mouse wheel pressed for temporary orbit.

- Select objects first to limit what displays during orbit. Drag horizontally or vertically. Release and press **Esc** to end the active command.

- `NAVVCUBE` (`CUBE`) controls **ViewCube** (Mac **View → ViewCube → On**). Pick a face for a principal view, an edge for a two-axis view or a corner for an isometric orientation.

![Wireframe · Hidden · Shaded with edges](./assets/controls.svg)

- Use the viewport’s visual style control or `VSCURRENT` (`VS`). **2D Wireframe** reveals linework. **Hidden** suppresses edges behind faces. **Shaded with Edges** retains visible boundaries.

- **X-Ray** reveals internal overlap. **Realistic** displays assigned materials. These are view settings. Use `UCS` to change the drawing plane.
