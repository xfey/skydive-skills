---
name: fusion-fillet-chamfer
title: "Fillet radius laws, full rounds and chamfers"
description: "Specify rolling radius, chord width or bevel distances along selected edges."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Fillet", "Full Round Fillet", "Chamfer"]
sources:
  - title: "Autodesk Fusion · Fillet reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-REF-FILLET.htm"
  - title: "Autodesk Fusion · Chamfer reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-REF-CHAMFER.htm"
  - title: "Autodesk Fusion · Fusion keyboard shortcuts reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# Fillet radius laws, full rounds and chamfers

Press **F** for **Solid → Modify → Fillet**. Select edges in sets. Use **+** for a second set with a different radius.

- **Constant** maintains radius. **Chord Length** fixes the straight distance across the blend, so radius can change with the angle between faces.

- **Variable** accepts additional points along an edge. Set **Position** and **Radius** for each. Choose **Tangent (G1)** or **Curvature (G2)** for the transition into adjacent faces.

![Edge cross sections](./assets/controls.svg)

- **Full Round Fillet** replaces a center face with a round between its two sides. The neighboring geometry determines the size.

- **Modify → Chamfer** makes a straight bevel. Choose **Equal Distance**, **Two Distance** for independent setbacks or **Distance And Angle** to set the slope.
