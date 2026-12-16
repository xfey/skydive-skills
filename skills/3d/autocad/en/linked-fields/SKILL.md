---
name: autocad-linked-fields
title: "Object fields and update events"
description: "Reference a measured property in text and control when it recalculates."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Insert Field", "FIELD", "UPDATEFIELD", "FIELDEVAL"]
sources:
  - title: "AutoCAD · FIELD (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-742C92C3-1284-4722-B650-C46F9191C701.htm"
  - title: "AutoCAD · UPDATEFIELD (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-2B47D62E-19D0-4CA5-9AAC-1946132D2F62.htm"
  - title: "AutoCAD · FIELDEVAL (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-EF5D2DDE-A170-4BB4-8F76-7F3FAFE30E56.htm"
  - title: "AutoCAD for Mac · FIELD (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-742C92C3-1284-4722-B650-C46F9191C701.htm"
---

# Object fields and update events

`FIELD` creates field-bearing MTEXT. In an existing text editor use **Insert Field** at the insertion point. A table cell can host the same expression.

- Choose **Objects → Object**, click **Select Object**, then pick geometry. Choose a property such as Area for a closed polyline or Length for a line.

- Set numeric format and precision. **Additional Format** can apply a conversion factor and suffix. Use 0.000001 for mm² to m².

![Area / 60 × 40 · Edit / 80 × 40 · Update / 3200](./assets/controls.svg)

- `UPDATEFIELD` → select the containing text or table → **Enter** evaluates the reference. A deleted source can produce hash marks. Edit the field to reselect it.

- `FIELDEVAL` adds event flags for open 1, save 2, plot 4, eTransmit 8 and regeneration 16. Default 31 enables all. The Date field requires `UPDATEFIELD`.
