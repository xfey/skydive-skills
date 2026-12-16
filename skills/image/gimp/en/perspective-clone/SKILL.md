---
name: gimp-perspective-clone
title: "Perspective Clone plane registration"
description: "Adjust sampling scale along a receding plane before cloning."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Perspective Clone", "Plane lines", "Sample point", "Projected scale", "Paint & Type"]
sources:
  - title: "GIMP 3.0 — Perspective Clone"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-perspective-clone.html"
  - title: "GIMP 3.0 — Clone"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-clone.html"
---

# Perspective Clone plane registration

The perspective grid establishes a single plane. Source and target should share its vanishing directions.

`Tools > Paint Tools > Perspective Clone`

1. Choose the perspective adjustment mode. Drag the four grid corners until both families of lines follow the surface.
2. Switch to the cloning mode. Leave the grid in place while selecting the source.
3. **Cmd**-click (Windows/Linux **Ctrl**-click) a sample on the plane. Paint farther along the same surface to project the texture.

![Plane lines · Sample point · Projected scale](./assets/diagram.svg)

4. Use aligned sampling for neighboring strokes. Compare spacing at both near and far ends before extending the repair.
5. Return to perspective adjustment when moving to a differently oriented plane. Set a fresh source after changing the grid.
