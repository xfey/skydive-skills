---
name: gimp-handle-transform
title: "Handle Transform and fixed landmarks"
description: "Use one to four handles to register a layer against stationary points."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Handle Transform", "One translates", "Two rotate", "Four project", "Transform"]
sources:
  - title: "GIMP 3.0 — Handle Transform"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-handle-transform.html"
  - title: "GIMP 3.0 — Transform Tools"
    url: "https://docs.gimp.org/3.0/en/gimp-tools-transform.html"
---

# Handle Transform and fixed landmarks

Dragging one handle leaves the others fixed. Handle count determines the available deformation.

`Tools > Transform Tools > Handle Transform` · **Shift+L**

1. Click to add the first handle in Add / Transform mode. Dragging one handle translates the target.
2. Add a second point. Drag around the fixed one to rotate and scale uniformly.
3. Three non-collinear points allow shear and unequal scaling. Place two along an edge that must stay registered.

![One translates · Two rotate · Four project](./assets/diagram.svg)

4. A fourth point enables perspective adjustment. Keep the points well separated to avoid unstable changes.
5. Use Move mode to reposition a handle without deforming pixels or Remove to reduce the count. Press **Enter** to apply.
