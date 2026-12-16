---
name: fusion-mesh-section
title: "Mesh section sketches and fitted curves"
description: "Extract a planar mesh section and reconstruct selectable sketch curves from its faceted trace."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Mesh Section", "Fit Curves to Mesh Section", "Sketch"]
sources:
  - title: "Autodesk Fusion · Create a mesh section sketch"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Mesh/files/MESH-CREATE-MESH-SECTION-SKETCH.htm"
  - title: "Autodesk Fusion · Fit curves to mesh sections"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-SKETCH-CREATE-FIT-CURVE-MESH-SECTION.htm"
---

# Mesh section sketches and fitted curves

Use **Mesh → Create → Create Mesh Section Sketch** to recover a cross-section without converting the entire mesh.

- Select a mesh body and **Section Plane**. Adjust **Distance** and **Angle** until an orange intersection line appears. Use **Numerical Inputs** for exact stations.

- Edit the resulting sketch. The mesh section serves as a trace. Open **Sketch → Create → Fit Curves to Mesh Section** to create normal sketch entities.

![Mesh slice to sketch profile](./assets/controls.svg)

- Choose a curve type, then pick its start and end on the trace. Split the fit at corners and use tangent joins for smooth transitions between spans.

- Close endpoints for a filled extrusion profile or retain an open chain for a surface loft. To move the slice, edit the **Mesh Section** feature in the timeline.
