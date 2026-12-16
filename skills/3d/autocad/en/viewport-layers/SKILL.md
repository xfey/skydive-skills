---
name: autocad-viewport-layers
title: "Viewport layer overrides and VP Freeze"
description: "Give the same model different layer visibility and properties in each layout viewport."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["VP Freeze", "VPLAYER", "LA", "LAYER", "VP Color", "VP Linetype"]
sources:
  - title: "AutoCAD · VPLAYER (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-EB4DA3DA-5466-4D48-9AEC-6828B82BDEF9.htm"
  - title: "AutoCAD · To Override Layer Properties in a Layout Viewport"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-C96B67FA-B992-4C49-BB72-FB3E44FFB6BC.htm"
  - title: "AutoCAD · Layer Properties Manager"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-B297EBD9-D68C-47E1-87CE-1B3798496599.htm"
  - title: "AutoCAD for Mac · VPLAYER (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-EB4DA3DA-5466-4D48-9AEC-6828B82BDEF9.htm"
---

# Viewport layer overrides and VP Freeze

Double-click inside a layout viewport. Open `LAYER` (`LA`) for **Layer Properties Manager** or use `VPLAYER` for explicit viewport selection on either platform.

- **VP Freeze** hides the layer in the current viewport. Globally frozen or off layers must first be thawed and turned on to appear anywhere.

- **New VP Freeze** supplies the default for newly created viewports. It leaves existing viewport choices intact.

![Global / ByLayer · VP Color + Linetype · VP Freeze](./assets/controls.svg)

- **VP Color**, **VP Linetype** and **VP Lineweight** replace the corresponding global values here. Objects must use ByLayer for that property.

- `VPLAYER` → **Color** or **Ltype** → value → layer names → **Current** or **Select** applies an override to one or more viewports.

- Right-click an override cell and remove that override for the current viewport to resume global inheritance. Matching the old color manually leaves an override.
