---
name: affinity-designer-point-transform
title: "Point transforms about a snapped origin"
description: "Match a source node to a target by scaling and rotating around a fixed point."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Transform origin", "Scale", "Rotation", "Point Transform Tool"]
sources:
  - title: "Affinity Designer 2 · Point Transform Tool"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Tools/tools_pointTransform.html"
  - title: "Affinity Designer 2 · Transforming objects"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ObjectControl/transform.html"
  - title: "Affinity Designer 2 · Keyboard shortcuts"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Point transforms about a snapped origin

Match a source node to a target by scaling and rotating around a fixed point.

1. With **Point Transform Tool (F)** select the artwork. Drag its transform origin to the point that must stay fixed. It can sit on another object’s node or outline.

2. Enable **Align to nodes of selected curves** for matching coordinates or **Snap to geometry of selected curves** to land directly on a path. For type, **Text Baseline Mode** exposes a reference line.

![Point transforms about a snapped origin · Transform origin · Scale · Rotation](./assets/controls.svg)

3. Drag a second node of the source toward its destination. The dotted radius from the pivot controls scale, and its change of angle controls rotation. Doubling the radius gives **200%** scale.

4. During the drag read **ΔX**, **ΔY**, **S** and **ΔR** in **Transform**. Hold **Shift** for scaling alone or **⌘** (**Ctrl**) for rotation alone. For axonometric work activate the intended grid plane first so the point transform follows that plane.
