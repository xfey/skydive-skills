---
name: autocad-layer-filters-states
title: "Layer filters and saved layer states"
description: "Limit a layer list dynamically or restore a named combination of settings."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Layer States Manager", "LAYERSTATE", "LAS", "LA", "Layer Filter"]
sources:
  - title: "AutoCAD · LAYERSTATE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-F1453A4F-C184-40D9-9EE1-E1149812501A.htm"
  - title: "AutoCAD · Layer States Manager"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-3E0F662B-226F-4A27-B5BB-D15252CC994C.htm"
  - title: "AutoCAD · Have You Tried: Creating and Applying a Layer Filter"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-DidYouKnow/files/GUID-46F22B6E-D087-4AB4-8D4F-580E0E75FAD3.htm"
  - title: "AutoCAD · Layer Properties Manager"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-B297EBD9-D68C-47E1-87CE-1B3798496599.htm"
  - title: "AutoCAD for Mac · LAYERSTATE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-2BD44182-CA38-40E4-8ECD-F7D478D4B650.htm"
---

# Layer filters and saved layer states

On Windows, run `LA` and open the filter tree. **New Property Filter** evaluates criteria against layer names and properties each time the list changes.

- Use `A-*` in Name for a prefix. Criteria in one row must all match. Additional rows supply alternatives.

- **New Group Filter** takes manually dragged layer rows. Choosing a filter changes the list. It leaves geometry visibility alone.

![Property / A-* · Group / manual · State / restore](./assets/controls.svg)

- `LAYERSTATE` (`LAS`) opens **Layer States Manager** on both platforms. **New** saves the current layer settings under a name.

- Choose the properties to restore. Restore On/Off and Freeze/Thaw alone to preserve later color changes. In a viewport choose whether to apply overrides.

- **Export** writes a `.las` file. **Import** makes the state available in another drawing. Restore it to apply its settings.
