---
name: autocad-dimension-styles
title: "Dimension fit, units and tolerances"
description: "Separate graphic scale, measurement conversion and tolerance display."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Tolerances", "DIMSTYLE", "D", "DIMSCALE", "DIMLFAC", "DIMALT", "DIMTOL"]
sources:
  - title: "AutoCAD · DIMSTYLE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-39D6E54F-E12F-46A4-9DD1-68D9357289E4.htm"
  - title: "AutoCAD · Fit Tab (Dimension Style Manager)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-17FAE4A5-34C7-4D87-BFC5-E3791C083E73.htm"
  - title: "AutoCAD · Primary Units Tab (Dimension Style Manager)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-2D1177AB-3130-4522-A631-AA28493529DC.htm"
  - title: "AutoCAD · Tolerances Tab (Dimension Style Manager)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-BE52ACEE-A046-412D-AEC8-593B9DEB674D.htm"
  - title: "AutoCAD for Mac · DIMSTYLE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-39D6E54F-E12F-46A4-9DD1-68D9357289E4.htm"
---

# Dimension fit, units and tolerances

`DIMSTYLE` (`D`) opens **Dimension Style Manager** (Mac **Dimension → Dimension Style**). Use **New** based on an existing style or **Modify** its users together.

- **Fit** decides whether text, arrows or both move outside crowded extension lines. **Text** and **Symbols and Arrows** set height and arrow size.

- Overall scale (`DIMSCALE`) sizes non-annotative graphics. Annotative styles use the current annotation scale. Neither changes the measured distance.

![Primary / mm · Alternate / in · Symmetrical / ±](./assets/controls.svg)

- **Primary Units** sets format, precision, rounding and zero suppression. Measurement scale (`DIMLFAC`) multiplies linear readings. Leave it at 1 for native units.

- **Alternate Units** adds a converted value. For mm to inches use a multiplier of 1/25.4 and set its own precision and placement.

- **Tolerances** offers Symmetrical (±), Deviation (separate upper and lower values) or Limits (maximum and minimum sizes). Set tolerance precision independently.
