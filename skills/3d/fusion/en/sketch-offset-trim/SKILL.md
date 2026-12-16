---
name: fusion-sketch-offset-trim
title: "Sketch offsets, trimming and extension"
description: "Maintain a parallel contour, free its distance or clean up intersections at curve boundaries."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Offset", "Trim", "Extend"]
sources:
  - title: "Autodesk Fusion · Offset sketch geometry"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-OFFSET.htm"
  - title: "Autodesk Fusion · Trim or extend sketch geometry"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-TRIM-EXTEND.htm"
  - title: "Autodesk Fusion · Fusion keyboard shortcuts reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# Sketch offsets, trimming and extension

Under **Sketch → Modify**, **Offset** creates geometry. **Trim** and **Extend** change the span of existing curves.

- Press **O** and select a curve, chain or profile. Use **One Side** for a single offset, **Two Sides** for independent distances or **Symmetric** for equal distances about the source.

- Delete the offset dimension to free the distance while keeping the relationship. Right-click its glyph → **Add Offset Dimension** to restore the control. Deleting the glyph removes the association.

![Curve edits at boundaries](./assets/controls.svg)

- **Trim** (**T**) removes the portion under the pointer up to adjacent intersections. Hover on the unwanted side of the crossing before clicking.

- **Extend** lengthens the end nearest the pointer until it meets another curve. Use **Coincident** if two endpoints subsequently need to stay together.
