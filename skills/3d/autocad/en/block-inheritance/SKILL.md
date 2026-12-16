---
name: autocad-block-inheritance
title: "Block Editor, layer 0 and reference properties"
description: "Predict which nested components respond to insertion layers or instance colors."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Layer 0", "BEDIT", "BE", "BSAVE", "BCLOSE", "ByLayer", "ByBlock"]
sources:
  - title: "AutoCAD · BEDIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-D57D4195-72FC-4FA5-B9F4-E021291D808C.htm"
  - title: "AutoCAD · Block Object Properties Reference"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-25E9F20C-D146-426C-8815-37DF48D2D33F.htm"
  - title: "AutoCAD · About Modifying Block Definitions"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-BBD754F5-D51F-4692-8194-49E5B130CE68.htm"
  - title: "AutoCAD for Mac · BEDIT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-DE7688D9-67B1-4C4F-B530-26FD7F0DBE0B.htm"
---

# Block Editor, layer 0 and reference properties

`BEDIT` (`BE`) opens a shared definition (Mac **Tools → Block Editor**). Pick a definition, then inspect each component’s layer and color in Properties.

- Layer **0** plus **ByLayer** gives the component the insertion layer’s properties. Moving the reference between layers changes its appearance.

- A named internal layer with ByLayer retains its own layer’s color and linetype. The insertion layer still controls visibility of the whole reference.

![Layer 0 / ByLayer · Reference / ByBlock · Named / ByLayer](./assets/controls.svg)

- **ByBlock** follows the corresponding reference property, including a color assigned directly to one insertion. If that reference uses ByLayer, its layer supplies the value.

- An explicit component color stays fixed. Color, lineweight and linetype can follow different rules on the same component.

- `BSAVE` commits definition edits to the drawing. `BCLOSE` exits. Change a reference in Properties when only one occurrence needs a different color.
