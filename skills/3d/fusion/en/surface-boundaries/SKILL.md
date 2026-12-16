---
name: fusion-surface-boundaries
title: "Surface extrusion, loft, patch and trim boundaries"
description: "Build open sheets, close edge loops and extend surfaces past their trimming intersection."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Surface", "Patch", "Loft", "Trim"]
sources:
  - title: "Autodesk Fusion · Extrude a surface body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Patch/files/SFC-EXTRUDE.htm"
  - title: "Autodesk Fusion · Loft a surface body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Patch/files/SFC-LOFT.htm"
  - title: "Autodesk Fusion · Patch open areas on a surface body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Patch/files/SFC-PATCH.htm"
  - title: "Autodesk Fusion · Extend a surface body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Patch/files/SFC-EXTEND.htm"
  - title: "Autodesk Fusion · Trim a surface body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Patch/files/SFC-TRIM.htm"
---

# Surface extrusion, loft, patch and trim boundaries

In **Design → Surface**, a surface body has no wall thickness. Its free edges can become boundaries for later tools.

- **Create → Extrude** sweeps a curve in a straight direction. Select an open chain for a sheet. A closed outline yields side walls with open ends.

- **Create → Loft** spans ordered curves or edges. Select **Rail** to constrain an edge path or **Centerline** to guide section orientation.

![Building surface boundaries](./assets/controls.svg)

- **Create → Patch** fills a closed boundary. Set G0, G1 or G2 against adjacent faces. Use **Interior Rails/Points** to influence the interior without moving the border.

- **Modify → Extend** lengthens selected edges with **Natural** or **Tangent** continuation. In **Modify → Trim**, pick the cutting tool first and click the portions to remove.
