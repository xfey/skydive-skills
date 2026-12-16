---
name: fusion-form-topology
title: "T-Spline bridges, welds, creases and B-Rep conversion"
description: "Connect open boundaries, control sharpness and resolve intersecting edges before conversion."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Bridge", "Weld Vertices", "Crease", "BRep"]
sources:
  - title: "Autodesk Fusion · Bridge between T-Spline faces and edges"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sculpt/files/GUID-F9C5EF6F-3C26-4C6E-82B7-3DEAE5B97882.htm"
  - title: "Autodesk Fusion · Join vertices on a T-Spline body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sculpt/files/GUID-7D4E313C-DD4A-4D01-A1BC-066865B16DC2.htm"
  - title: "Autodesk Fusion · Crease edges of T-Spline body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sculpt/files/GUID-B9D4880F-C1B5-4C20-AD18-6628D8C834A3.htm"
  - title: "Autodesk Fusion · Uncrease edges of T-Spline body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sculpt/files/FRM-UNCREASE.htm"
  - title: "Autodesk Fusion · Convert reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sculpt/files/GUID-05F58BC6-C2E8-4965-8CA8-E370CED415A5.htm"
---

# T-Spline bridges, welds, creases and B-Rep conversion

In **Form → Modify**, choose whether a gap needs new faces or coincident vertices need to become one.

- **Bridge** spans two boundaries. Use equal edge counts or a multiple on one side. Preview the face strips. Use **Flip Direction** for crossed correspondence or **Follow Curve** to steer the span.

- **Weld Vertices** collapses points to a selected vertex or midpoint. **Weld To Tolerance** can merge multiple close pairs, so limit the selection to the seam.

![Edits to the control cage](./assets/controls.svg)

- **Crease** sharpens selected edges without inserting a support loop. **UnCrease** restores smooth interpolation while retaining the cage topology.

- Use **Form → Utilities → Convert → T-Splines to BRep**. Closed valid forms produce solids, open forms produce surfaces. Inspect crossed edges in Box mode and move them apart before retrying.
