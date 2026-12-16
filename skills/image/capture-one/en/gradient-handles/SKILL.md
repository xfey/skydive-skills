---
name: capture-one-gradient-handles
title: "Linear and radial gradient handles"
description: "Distance between the boundary lines controls transition width. The middle line marks half strength."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Linear Gradient", "Radial Gradient", "Draw Mask Inside"]
sources:
  - title: "Editing the Linear Gradient Mask"
    url: "https://support.captureone.com/hc/en-us/articles/360002626538-Editing-the-Linear-Gradient-Mask"
  - title: "Creating a Radial Gradient Mask"
    url: "https://support.captureone.com/hc/en-us/articles/360002619037-Creating-a-Radial-Gradient-Mask"
  - title: "Editing the Radial Gradient Mask"
    url: "https://support.captureone.com/hc/en-us/articles/360002627458-Editing-the-Radial-Gradient-Mask"
  - title: "Combine Masks"
    url: "https://support.captureone.com/hc/en-us/articles/31021514753053-Combine-Masks"
---

# Linear and radial gradient handles

Distance between the boundary lines controls transition width. The middle line marks half strength.

1. In **Layers & Masks** press **L** and drag from the strong side toward zero. Hold **Shift** during creation to snap the angle in 45° increments.

2. Drag an outer line with **⌥** (Windows **Alt**) to move that edge alone. Hold **Shift** instead for symmetric resizing around the middle line.

![Linear (100% → 50% → 0%) · Independent edge (Fixed center) · Radial (Inner and outer rings)](./assets/controls.svg)

3. Press **T** and drag from the center for a radial mask. Start with **Shift** for a circle or **⌥** (Windows **Alt**) to draw from a corner.

4. Right-click the radial cursor and toggle **Draw Mask Inside** for the fill direction. **Shift**-drag an inner or outer ring to change feathering with the center ring fixed.
