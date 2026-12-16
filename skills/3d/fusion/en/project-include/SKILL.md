---
name: fusion-project-include
title: "Project, Intersect and Include 3D Geometry"
description: "Choose a planar footprint, a true section or a spatial reference and repair projection links."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Projection Link", "Intersect", "Include 3D Geometry"]
sources:
  - title: "Autodesk Fusion · Project and include geometry in sketches"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-SKETCH-CREATE-PROJECT-INCLUDE.htm"
  - title: "Autodesk Fusion · Project geometry onto a sketch plane"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/GUID-850061C4-71F5-4418-AF9C-F0D232022F9C.htm"
  - title: "Autodesk Fusion · Intersect geometry"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/GUID-58ECBE5C-6220-4767-B3A9-06022C49A3E6.htm"
  - title: "Autodesk Fusion · Include 3D geometry"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-INCLUDE-3D-GEOMETRY.htm"
  - title: "Autodesk Fusion · Fusion keyboard shortcuts reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# Project, Intersect and Include 3D Geometry

Open **Sketch → Create → Project/Include**. Each command places reference geometry in the active sketch.

- **Project** (**P**) flattens selected geometry onto the sketch plane along its normal. Choose **Specified Entities** for individual edges or **Bodies** for a body silhouette.

- **Intersect** returns only where the plane cuts the selection. An oblique edge crossing it gives a point. A solid crossing it can yield closed section curves.

![Three ways to reference an edge](./assets/controls.svg)

- **Include 3D Geometry** retains spatial position. For a curve mapped onto a curved face, use **Project To Surface** instead.

- Keep **Projection Link** for associative updates. If a source disappears, right-click the timeline sketch → **Manage Lost Projections** and use **Re-Link** to substitute an edge or **Break Link** to retain the current shape.
