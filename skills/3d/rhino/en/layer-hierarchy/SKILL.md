---
name: rhino-layer-hierarchy
title: "Layer hierarchy, object attributes and locks"
description: "Organize objects with sublayers and distinguish inherited states from local settings."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Layer", "NamedSelections", "Layers", "Sublayers", "Lock"]
sources:
  - title: "McNeel · Rhino 8 · Layer"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/layer.htm"
  - title: "McNeel · Rhino 8 · NamedSelections"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/namedselections.htm"
---

# Layer hierarchy, object attributes and locks

The **Layers** panel (`_Layer`) has separate columns for drawing destination, visibility and selection locks.

- Use **New Sublayer** on a selected row. With no objects selected, choose a layer in the status bar pop-up to make it current. Existing objects stay on their layers.

- To reassign a selection right-click the destination and choose **Change Object Layer**. **Copy Objects to Layer** leaves the originals in place.

![Layer hierarchy, object attributes and locks · Parent off / Parent on](./assets/controls.svg)

- A half-lit bulb or partial padlock indicates a parent override. Turn on or unlock the parent first. Children individually switched off stay off when it returns.

- Set color, material, linetype and print width by column. Objects set to **By Layer** follow the corresponding property. Use **Named Selections** (`_NamedSelections`) for cross-layer recall.
