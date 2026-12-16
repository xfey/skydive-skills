---
name: illustrator-perspective-signage
title: "Put matching signs on two perspective planes"
description: "Transfer flat graphics onto left and right grid planes and move them without losing convergence."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Perspective Grid, Perspective Selection, vanishing point]
sources:
  - title: "Draw objects in perspective"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/reshape-transform-objects/draw-objects-in-perspective.html"
  - title: "Draw and modify objects on the perspective grid"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/reshape-transform-objects/draw-and-modify-objects-on-perspective-grid.html"
  - title: "Default keyboard shortcuts for Illustrator"
    url: "https://helpx.adobe.com/illustrator/desktop/get-started/preferences-and-settings/default-keyboard-shortcuts-for-illustrator.html"
---

# Put matching signs on two perspective planes

The signs on either side of a street corner share a horizon. Their upper edges converge toward different vanishing points.

1. Group the flat sign with **Cmd+G** (Windows **Ctrl+G**) and keep a second copy. Press **Shift+P** for **Perspective Grid** and use a two-point grid.
2. Use **Perspective Selection (Shift+V)** and press **1** on the main keyboard for the left plane. Drag the first flat sign onto the grid.

![Choose the active wall · 1 · left plane · 3 · right plane](./assets/setup.svg)

3. Press **3** for the right plane and drag the second copy onto it. Match the nearest corners at the same height on the central vertical.
4. With **Shift+V** move a sign toward its vanishing point to reduce apparent size. Use **2** for ground artwork and **4** to deselect all planes.
5. Hide the grid with **Shift+Cmd+I** (Windows **Shift+Ctrl+I**). To keep the projected appearance and edit freely use `Object > Perspective > Release with Perspective`.

![Two signs share one horizon · Match corners at the vertical · Edges converge with the grid hidden](./assets/result.svg)
