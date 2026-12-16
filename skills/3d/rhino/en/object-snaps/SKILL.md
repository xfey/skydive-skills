---
name: rhino-object-snaps
title: "Persistent, one-shot and projected object snaps"
description: "Choose Osnap targets and control whether picks retain their elevation."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["ShowOsnap", "ProjectOsnap", "Osnap", "Object snaps", "One-shot", "Project"]
sources:
  - title: "McNeel · Rhino 8 · Object snaps"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/user_interface/object_snaps.htm"
  - title: "McNeel · Rhino 8 · Accurate drawing"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/user_interface/accurate_modeling.htm"
---

# Persistent, one-shot and projected object snaps

The **Osnap** panel (`_ShowOsnap`) holds persistent modes. The marker shows which feature will supply the next point.

- Check **End**, **Mid** or **Int** for endpoints, halfway along a curve or intersections. **Near** follows the curve continuously. **Point** targets point objects.

- Use **Cen** for a circle or arc center and **Quad** for quadrant points. After fixing the first line point, **Perp** makes a perpendicular and **Tan** a tangent at the target.

![Persistent, one-shot and projected object snaps · End · Mid · Int / Cen · Quad · Tan / Project](./assets/controls.svg)

- Right-click one checkbox to isolate it, then right-click again to restore. At a point prompt Shift-click a checkbox or choose **Tools → Object Snap** for a one-shot override. **Disable** suspends the persistent set.

- **Project** (`_ProjectOsnap`) returns the snap projected to the active construction plane. Clear it to pick the original 3D point.
