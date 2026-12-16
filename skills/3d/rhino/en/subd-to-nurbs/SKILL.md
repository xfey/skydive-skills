---
name: rhino-subd-to-nurbs
title: "ToNURBS face packing and extraordinary vertices"
description: "Control patch count and smoothness near irregular SubD vertices during conversion."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["ToNURBS", "Zebra", "SubD", "Face packing", "Extraordinary Vertex"]
sources:
  - title: "McNeel · Rhino 8 · ToNURBS"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/tonurbs.htm"
  - title: "McNeel · Rhino 8 · Zebra"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/zebra.htm"
---

# ToNURBS face packing and extraordinary vertices

Run `_ToNURBS` on a SubD from the command line. Set **DeleteInput=No** to retain the editable SubD alongside its polysurface conversion.

- With **Faces → Packed**, rectangular grids of compatible quads form larger surfaces. **ShowFacePacks** colors the groups. **Unpacked** gives a separate surface for each quad.

- An extraordinary interior vertex has a valence other than four. Around these points **ExtraordinaryVertex** controls how closely the conversion follows the original shape.

![ToNURBS face packing and extraordinary vertices · Unpacked / Packed / Valence 5](./assets/controls.svg)

- **G0** stays closest. **G1** trades some fit for tangency. **G1x** limits normal deviation where possible. **G1xx** adds double knots and control points to improve stripe flow.

- **G2** forces curvature continuity and can introduce a local bulge or dent. Use **Zebra** (`_Zebra`) around the star before choosing the final setting.
