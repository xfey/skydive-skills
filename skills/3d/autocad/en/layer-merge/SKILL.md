---
name: autocad-layer-merge
title: "Make current and merge layers"
description: "Distinguish changing the drawing destination from consolidating existing geometry."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Merge Layers", "LAYMCUR", "LAYMRG"]
sources:
  - title: "AutoCAD · LAYMCUR (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-E44FA50E-DB98-48C4-AE6B-052ED7287497.htm"
  - title: "AutoCAD · LAYMRG (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-7D66940F-EC67-4DEC-89BC-82B887EABD6E.htm"
  - title: "AutoCAD for Mac · LAYMCUR (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-E44FA50E-DB98-48C4-AE6B-052ED7287497.htm"
  - title: "AutoCAD for Mac · LAYMRG (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-7D66940F-EC67-4DEC-89BC-82B887EABD6E.htm"
---

# Make current and merge layers

`LAYMCUR` (**Make Object’s Layer Current**) picks a sample. On Mac use **Window → Properties Inspector → Make Current**.

- The current layer controls most newly drawn objects. The sample and existing objects keep their layer assignments.

- To move only selected objects, preselect them and choose a layer in Properties (**⌘5** on Mac, **Ctrl+1** on Windows). Clear selection before changing the drawing layer.

![Current / new only · Assign / selection · Merge / whole layer](./assets/controls.svg)

- `LAYMRG` takes one or more source layers by object or **Name**. End source selection with **Enter**, then choose a single target.

- Confirm to move all source-layer objects to the target and purge the old layers. The picked objects identify whole layers.

- ByLayer components pick up target values. Explicit colors and linetypes can survive the merge. Review those separately in Properties.
