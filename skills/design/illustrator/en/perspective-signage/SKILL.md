---
name: illustrator-perspective-signage
title: "Perspective Grid and Perspective Selection: active planes and projection"
description: "Perspective Grid defines vanishing points, and Perspective Selection projects, moves and releases artwork on a chosen plane."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Perspective Grid, Perspective Selection, two-point perspective, vanishing point]
sources:
  - title: "Draw objects in perspective"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/reshape-transform-objects/draw-objects-in-perspective.html"
  - title: "Draw and modify objects on the perspective grid"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/reshape-transform-objects/draw-and-modify-objects-on-perspective-grid.html"
  - title: "Default keyboard shortcuts for Illustrator"
    url: "https://helpx.adobe.com/illustrator/desktop/get-started/preferences-and-settings/default-keyboard-shortcuts-for-illustrator.html"
---

# Perspective Grid and Perspective Selection: active planes and projection

The active plane determines which edges converge. Moving artwork toward its vanishing point reduces its apparent size.

1. **Set the grid.** Press **Shift+P** for **Perspective Grid**. Choose a preset under `View > Perspective Grid > Two Point Perspective`. Drag the horizon and vanishing point controls to set convergence.
2. **Switch planes.** With **Perspective Selection (Shift+V)** use the plane widget or press **1** for left, **2** for horizontal, **3** for right or **4** for no active plane.

![Choose the active plane · 1 · left plane · 3 · right plane](./assets/setup.svg)

3. **Project.** Drag flat artwork onto the active plane with **Shift+V**. Group multiple parts first with **Cmd+G** (Windows **Ctrl+G**) to preserve their relative positions.
4. **Move in perspective.** Drag with **Shift+V** to maintain convergence. Hold **Shift** to constrain movement or press a plane number during the drag to transfer the artwork.
5. **Hide or release.** **Shift+Cmd+I** (Windows **Shift+Ctrl+I**) toggles grid visibility. `Object > Perspective > Release with Perspective` retains the projected shape as ordinary artwork and ends plane-aware movement.

![Two-point perspective · Align vertices on the vertical · Projection survives hiding the grid](./assets/result.svg)
