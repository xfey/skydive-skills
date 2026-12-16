---
name: figma-perspective-cards
title: "3D transform, depth and parent perspective"
description: "Rotate editable layers in a shared 3D space and control perspective distance independently of layer depth."
app: figma
app_name: "Figma"
app_version: "2026+"
category: design
lang: en
os: [macos, windows]
tags: [3D transform, perspective, depth, backface]
sources:
  - title: "Use 3D transform and perspective effects in Figma Design."
    url: "https://help.figma.com/hc/en-us/articles/44568893374999-Use-3D-transform-and-perspective-effects-in-Figma-Design"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 3D transform, depth and parent perspective

**3D transform** positions a layer in space. **Perspective** sets the viewing distance for its parent frame. Editing requires a Full seat.

- To give multiple layers a shared parent first, select them and run Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Frame selection**. Select a child and choose **Effects → + → 3D transform**. Drag the axis handles or enter angles. X tilts vertically, Y turns sideways and Z rotates in the canvas plane.

- Set the origin point to change the pivot. **Backface** determines whether the reverse side displays a mirrored front when rotated away.

- On the parent frame choose **Keep nested layers 3D**, then **Effects → + → Perspective**. A shorter distance increases apparent size differences.

![Two opposing rotations share a parent viewpoint](./assets/perspective-cards.svg)

- Adjust **Depth** on the child to move it along Z. If the change is invisible, check for **Turn into flat plane** on ancestors and add parent perspective or rotation.

- In **Dev Mode** (**Shift+D**), inspect **translateZ**, **transform-style** and **perspective** for the corresponding CSS values.
