---
name: fusion-sketch-profiles
title: "Sketch profiles, construction lines and remaining motion"
description: "Read profile shading separately from constraint colors and locate movable curves."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Sketch Palette", "Construction", "Under-Constrained"]
sources:
  - title: "Autodesk Fusion · Sketches in Fusion"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-3D-SKETCH.htm"
  - title: "Autodesk Fusion · Create construction geometry in a sketch"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-CONSTRUCTION-GEOMETRY.htm"
  - title: "Autodesk Fusion · Find underconstrained sketch geometry"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-FIND-UNDERCONSTRAINED.htm"
  - title: "Autodesk Fusion · Fusion keyboard shortcuts reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# Sketch profiles, construction lines and remaining motion

In **Design → Create Sketch**, pick a plane or planar face. Turn on **Sketch Palette → Show Profile** to see closed planar regions.

- Blue shading marks a selectable region for solid extrusion. A gap between endpoints prevents closure. Use **Constraints → Coincident** on both endpoints to seal it.

- In the standard light canvas, movable sketch curves are blue and fully constrained ones turn black. A closed rectangle with width and height can still slide until its position is defined.

![Closed profiles and line states](./assets/controls.svg)

- Select geometry and press **X** for **Normal/Construction**. Dashed construction lines accept constraints and dimensions without dividing a profile.

- **Sketch Palette → Find Under-Constrained** lists remaining entities. Select a row to zoom to it. Constrain a corner to the origin to remove both translations.
