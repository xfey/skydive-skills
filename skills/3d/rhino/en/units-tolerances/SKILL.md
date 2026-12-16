---
name: rhino-units-tolerances
title: "Model units and joining tolerances"
description: "Relate document precision to feature size, intersections and edge gaps."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["DocumentProperties", "Join", "Model units", "Absolute tolerance", "Angle tolerance"]
sources:
  - title: "McNeel · Rhino 8 · Units properties"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/documentproperties/units.htm"
  - title: "McNeel · Rhino 8 · Join"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/join.htm"
  - title: "McNeel · Rhino 8 · DocumentProperties"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/documentproperties.htm"
---

# Model units and joining tolerances

Open **File → Properties → Units** (`_DocumentProperties`). Model units describe geometry, while layout units describe the sheet.

- When changing units, scale the geometry to preserve physical length. Converting 1 inch to millimeters then gives 25.4. Declining scaling keeps the numeric value 1.

- **Absolute tolerance** governs approximate calculations including trims, offsets and Boolean intersections. A starting range is 0.001–0.01 model units with the smallest feature at least 10 times the tolerance.

![Model units and joining tolerances · Tolerance t / Join test / Small feature](./assets/controls.svg)

- For surface edges **Join** (`_Join`) checks a gap of up to twice absolute tolerance. It records adjacency without rebuilding the faces. Tightening the setting later leaves old joins intact.

- **Angle tolerance** is in degrees and affects tangency tests. Display precision only rounds the reported number.
