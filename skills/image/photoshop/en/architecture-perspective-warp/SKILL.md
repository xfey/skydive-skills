---
name: photoshop-architecture-perspective-warp
title: "Perspective Warp layout, linked planes and edge constraints"
description: "Fit connected quads in Layout, then straighten selected edges or apply automatic perspective corrections in Warp."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [Perspective Warp, architecture, keystone, verticals]
sources:
  - title: "Define planes to adjust perspective in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/repair-retouch/clean-restore-images/define-planes-to-adjust-perspective.html"
  - title: "Adjust image perspective in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/repair-retouch/clean-restore-images/manipulate-the-planes-to-adjust-perspective.html"
---

# Perspective Warp layout, linked planes and edge constraints

Perspective Warp corrects convergence by remapping flat planes. For curved edges caused by barrel or pincushion distortion, use `Filter > Lens Correction` first.

1. Duplicate with **Cmd+J** (Windows **Ctrl+J**). Choose `Edit > Perspective Warp` or press **Cmd+F** (Windows **Ctrl+F**) and search for `Perspective Warp`. In **Layout**, fit a quad to the perspective lines of one plane.
2. Draw another quad near a shared edge and release when the edges highlight blue. Joined edges move together. Leave a gap for independent planes.
3. Switch to **Warp** to drag corners. **Shift-click** a near-horizontal or near-vertical edge to straighten and lock it. Yellow means locked. Repeat to release.

![Two façades · Converging posts, Shared edge, Locked uprights](./assets/diagram.svg)

4. The three automatic controls straighten horizontal edges, vertical edges or both. Use one axis to preserve convergence on the other.
5. Commit with **Return** (Windows **Enter**). Hide the lower copy and crop the transparent wedges with **C**.

![Plane controls · Layout, Warp, Free edge](./assets/settings.svg)
