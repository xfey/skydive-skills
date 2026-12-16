---
name: rhino-subd-creases
title: "Weighted soft creases and hard SubD edges"
description: "Vary sharpness along an edge chain while retaining a continuous soft transition."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Crease", "RemoveCrease", "SubDCrease", "SelSubDEdges", "ShowEdges", "SubD", "Soft Crease", "Weight"]
sources:
  - title: "McNeel · Rhino 8 · Crease"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/crease.htm"
  - title: "McNeel · Rhino 8 · SubDDisplayToggle"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/subddisplaytoggle.htm"
  - title: "McNeel · Rhino 8 · ShowEdges"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/showedges.htm"
---

# Weighted soft creases and hard SubD edges

Use **SubD → Edit Tools** to control sharpness independently of the number of supporting loops.

- **Hard Crease** (`_Crease`) sharpens selected edges or vertices. **Remove Crease** (`_RemoveCrease`) smooths them and can clear assigned weights.

- In Rhino 8 choose **Soft Crease** (`_SubDCrease`), select edge chains and enter 0–100. Click a weight label to change a location. **ConstantWeight** applies one value across the selection.

![Weighted soft creases and hard SubD edges · 0% / 100% · Soft / Hard Crease](./assets/controls.svg)

- Even 100% keeps a soft crease with continuous tangency and curvature. **CreaseAll** switches the selection to hard creases. Compare in Smooth display using Tab.

- Use **Select SubD Edges** (`_SelSubDEdges`) with **Weighted** to recover weighted edges. **Show Edges** (`_ShowEdges`) can highlight the soft creases.
