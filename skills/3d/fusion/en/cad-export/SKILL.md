---
name: fusion-cad-export
title: "Fusion archives, STEP, IGES and sketch DXF"
description: "Preserve design history, exchange boundary geometry or export a planar cutting profile."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["F3D", "F3Z", "STEP", "IGES", "DXF"]
sources:
  - title: "Autodesk Fusion · Export designs"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Designs/files/ASM-EXPORT-DESIGN.htm"
  - title: "Autodesk Fusion · Export sketch as DXF"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/GUID-BC1A5C26-F7DC-499B-8411-5C191784BA3D.htm"
  - title: "Autodesk Fusion · Export flat pattern as DXF"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sheet-Metal/files/GUID-9C211F95-7739-460F-BCA4-100AF6A444A2.htm"
---

# Fusion archives, STEP, IGES and sketch DXF

In **File → Export**, enter **Name**, select **Type** and choose a destination. Select the representation needed by the receiving application.

- Native **.f3d** preserves a self-contained design and its recorded timeline. A distributed design with external references uses **.f3z** to package the related designs together.

- **STEP** exchanges solid and surface geometry with CAD systems. **IGES** is useful for surface exchange. Both transfer evaluated geometry without Fusion sketch constraints or feature history.

![What travels with the file](./assets/controls.svg)

- For a planar profile right-click the sketch in the Browser → **Export DXF**. Select units and decide whether **Visible Geometry** includes points, projected geometry or construction geometry.

- For developed sheet metal activate the flat pattern and use its **Export DXF**. That output can separate bend center and extent lines from the cutting outlines.
