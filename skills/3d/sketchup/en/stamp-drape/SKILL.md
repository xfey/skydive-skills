---
name: sketchup-stamp-drape
title: "Stamp pads and Drape boundaries"
description: "Change terrain elevation with a transition band or split its surface along projected edges."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Stamp", "Drape", "Offset", "Terrain", "TIN"]
sources:
  - title: "SketchUp · Placing Models and Objects on Terrain"
    url: "https://help.sketchup.com/en/sketchup/placing-models-and-objects-your-terrain"
  - title: "SketchUp · Sculpting and Fine Tuning Terrain"
    url: "https://help.sketchup.com/en/sketchup/sculpting-and-fine-tuning-terrain"
  - title: "SketchUp · Creating 3D Terrain"
    url: "https://help.sketchup.com/en/sketchup/creating-terrain-scratch"
---

# Stamp pads and Drape boundaries

Place the source vertically above a terrain group. **Tools → Sandbox → Stamp** uses its footprint to change elevations. **Drape** projects selected edges vertically onto the mesh.

- For Stamp, close open groups and components. Activate the tool, click the source object and enter **Offset**, for example `2m`, before clicking the target terrain.

- Move vertically to set the pad elevation and click to finish. A wider offset makes a gentler transition for the same height change. Allow room inside the mesh boundary.

![Stamp  ·  pad and banks · Drape  ·  follow the mesh](./assets/controls.svg)

- For Drape, preselect the source edges above the mesh. Activate **Drape** and click the receiving terrain. The source remains and the projected segments follow each triangle.

- Open the terrain group to select a closed projected patch for painting. A gap in the loop or a boundary extending off the mesh can leave the surface connected.

- Use terrain with one height at each plan position. Overhangs can give a vertical projection multiple intersections and make the result ambiguous.
