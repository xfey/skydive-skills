---
name: rhino-subd-form
title: "SubD cages, MultiPipe junctions and reflection"
description: "Set initial topology and maintain symmetry while editing the smooth limit form."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["SubDBox", "SubDDisplayToggle", "MultiPipe", "Reflect", "RemoveSymmetry", "Box", "Smooth"]
sources:
  - title: "McNeel · Rhino 8 · SubDBox"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/subdprimitives.htm"
  - title: "McNeel · Rhino 8 · SubDDisplayToggle"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/subddisplaytoggle.htm"
  - title: "McNeel · Rhino 8 · MultiPipe"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/multipipe.htm"
  - title: "McNeel · Rhino 8 · Reflect"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/subd_symmetry_commands.htm"
---

# SubD cages, MultiPipe junctions and reflection

Use **SubD → Primitives → Box** (`_SubDBox`). Set X, Y and Z face counts before defining the base and height. More divisions add editable loops.

- Press **Tab** (`_SubDDisplayToggle`) to compare Box and Smooth on all SubDs. During direction picking Tab locks the direction, so use the toolbar for display switching.

- For **SubD → MultiPipe** (`_MultiPipe`) select intersecting curves. **Radius** sets the approximate tube radius, **Cap** closes openings and **Struts** sets divisions between junctions. Use 0 for curved inputs.

![SubD cages, MultiPipe junctions and reflection · Box / Smooth / Reflect](./assets/controls.svg)

- **Reflect** (`_Reflect`) takes a SubD and two points defining a reflection plane. Arrows indicate the retained side. **Flip** swaps it. Nearby vertices move onto the plane.

- Edit the retained side to update its counterpart. Use **Remove Symmetry** (`_RemoveSymmetry`) to keep the generated form and allow asymmetric edits.
