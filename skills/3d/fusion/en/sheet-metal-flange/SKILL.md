---
name: fusion-sheet-metal-flange
title: "Base, edge and contour flanges and sketched bends"
description: "Choose the flange input, locate a bend relative to an edge or fold along sketch lines."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Flange", "Fold", "Bend"]
sources:
  - title: "Autodesk Fusion · Create base/edge/contour flange"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sheet-Metal/files/SM-CREATE-BASE-EDGE-CONTOUR-FLANGE.htm"
  - title: "Autodesk Fusion · Base/edge/contour flange reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sheet-Metal/files/SM-REF-BASE-EDGE-CONTOUR-FLANGE.htm"
  - title: "Autodesk Fusion · Fold sheet metal bodies"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sheet-Metal/files/GUID-D11BA900-A40A-4EC2-85E1-01CBF6BF642C.htm"
  - title: "Autodesk Fusion · Fold reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sheet-Metal/files/GUID-8411E354-D512-4E08-8049-85426B4A6CF0.htm"
---

# Base, edge and contour flanges and sketched bends

**Sheet Metal → Create → Flange** changes behavior with the selected sketch or sheet edge.

- A closed profile creates a base flange. Choose **Side 1**, **Side 2** or **Center** to locate the rule thickness relative to the sketch plane.

- Pick an existing edge for an edge flange. Set height, reference face and angle. **Bend Position** controls where the bend sits relative to the original edge. Use two offsets for a partial width.

![Flange inputs](./assets/controls.svg)

- An open chain defines a contour flange section. Specify its length normal to the sketch. The sheet metal rule supplies thickness and bend radii unless overridden.

- For a sketched bend use **Create → Fold**. Pick the **Stationary side**, then coplanar straight lines, farthest first. Set **Bend angle** and align each line to start, center or end of the bend.
