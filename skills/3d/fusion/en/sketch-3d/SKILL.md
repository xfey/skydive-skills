---
name: fusion-sketch-3d
title: "3D sketch planes, axes and path constraints"
description: "Change the temporary drawing plane and connect out-of-plane path segments for sweeps and lofts."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["3D Sketch", "Sketch Palette", "Manipulator"]
sources:
  - title: "Autodesk Fusion · Sketches in Fusion"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-3D-SKETCH.htm"
  - title: "Autodesk Fusion · 3D Sketch tools reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-REF-3D-SKETCH-SUPPORTED-CMD.htm"
  - title: "Autodesk Fusion · 3D Sketch constraints reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-REF-3D-SKETCH-SUPPORTED-CONSTRAINT.htm"
---

# 3D sketch planes, axes and path constraints

Start a sketch and enable **Sketch Palette → 3D Sketch** to let new points leave the initial plane.

- Start **Line** (**L**), **Arc** or **Spline**. Place the first point. Pick a plane on the 3D Sketch Manipulator to set a temporary drawing plane at that point.

- Use an axis for an orthogonal segment. Drag a rotation handle to tilt the plane by an angle. Orbit to see depth when points align in the current view.

![Spatial sketch manipulator](./assets/controls.svg)

- Apply **Coincident** at shared endpoints and **Tangent** at smooth transitions. A crossing seen in one view can still have a gap along the viewing axis.

- Use the connected chain as a sweep path. For a planar profile start a separate sketch on a plane normal to the path. Turning off **3D Sketch** leaves existing spatial points in place.
