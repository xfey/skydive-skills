---
name: autocad-dynamic-orientation
title: "Flip, alignment and polar stretch"
description: "Drive a reflection, automatic orientation or two-axis grip from a block parameter."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Polar Stretch", "BPARAMETER", "Dynamic Blocks", "BACTION", "BEDIT"]
sources:
  - title: "AutoCAD · BPARAMETER (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-E4460179-F0FC-4AC6-85D7-35B05D018D16.htm"
  - title: "AutoCAD · BACTION (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-98CCB318-60F6-46C9-8F90-C2B8614553C4.htm"
  - title: "AutoCAD · About Polar Stretch Actions"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-D48A291E-3085-4B16-B969-20CBD000501B.htm"
  - title: "AutoCAD · About Flip Actions"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-4B1B28A3-2E87-4EF4-AC01-2BB1C9116D04.htm"
  - title: "AutoCAD for Mac · About Adding Parameters to Dynamic Blocks"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-32F695C5-22D4-4C79-AB69-A18A6464D547.htm"
---

# Flip, alignment and polar stretch

In `BEDIT` add a `BPARAMETER` and inspect its grips. **Flip** takes two points for a reflection line and a location for the label.

- Pair it with a **Flip** action via `BACTION`. Include the geometry and any related parameters that must follow the reflection. Excluded components stay fixed.

- Name the two flip states in Properties. Clicking the arrow grip switches the selected subset between those states.

![Flip / axis · Alignment / tangent · Polar / length + angle](./assets/controls.svg)

- **Alignment** takes a base point and direction. Set tangent or perpendicular alignment. Drag its grip onto an eligible edge to orient the whole reference without an extra action.

- A **Polar** parameter exposes distance and angle from a base. Associate **Polar Stretch** with the moving end, then draw a crossing frame and select affected objects.

- At the rotation-only prompt select rigid details that should turn without stretching. Test changes of both angle and length on the reference.
