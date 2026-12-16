---
name: autocad-layer-isolation
title: "Layer Walk, isolate and freeze by picking"
description: "Inspect layer contents temporarily or hide everything except picked layers."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Layer Walk", "LAYWALK", "LAYISO", "LAYUNISO", "LAYFRZ"]
sources:
  - title: "AutoCAD · LAYWALK (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-5682CC98-D131-43B0-9E46-3A403E6FC087.htm"
  - title: "AutoCAD · LAYISO (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-E24B9866-9538-43BF-A3DF-AA7E2341C624.htm"
  - title: "AutoCAD · LAYUNISO (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-0795CBC9-7A9D-4A36-B49E-244C146FF6EA.htm"
  - title: "AutoCAD · LAYFRZ (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-E7DB1E23-EB54-4DB7-B168-7725DFE6F100.htm"
  - title: "AutoCAD for Mac · LAYISO (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-E24B9866-9538-43BF-A3DF-AA7E2341C624.htm"
---

# Layer Walk, isolate and freeze by picking

Windows `LAYWALK` (**Layer Walk**) previews layers from a list. Select several names to see them together. **Restore on exit** returns to the starting display.

- `LAYISO` takes objects on layers to keep. On Mac use **Window → Properties Inspector → Isolate Layer**.

- **Settings → Off** hides the other layers. In a layout choose **Vpfreeze** for local isolation. **Lock and fade** retains other layers as snap references.

![Pick middle layer · Keep / LAYISO · Hide / LAYFRZ](./assets/controls.svg)

- `LAYUNISO` reverses the preceding isolation. A blanket turn-on or thaw can expose layers that were hidden before isolation.

- `LAYFRZ` reverses the picking logic. Pick the layers to hide. **Settings → Viewports** selects global Freeze or local VP Freeze.

- For nested content inspect **Block Selection** before picking. **Entity** freezes the nested object’s layer. **None** freezes the containing block or xref layer.
