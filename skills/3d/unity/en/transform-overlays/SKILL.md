---
name: unity-transform-overlays
title: "Tool Settings, pivot position and handle axes"
description: "Separate the center of a group rotation from the orientation of its handles."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Overlays", "Pivot", "Center", "Local", "Global"]
sources:
  - title: "Unity 6 · Position GameObjects"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/PositioningGameObjects.html"
  - title: "Unity 6 · Display or hide an overlay"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/display-and-hide-overlay.html"
---

# Tool Settings, pivot position and handle axes

**Scene → Overlays → Tool Settings**

Separate the center of a group rotation from the orientation of its handles.

- Press **backtick** over Scene to toggle individual overlays. **Shift+backtick** hides or restores the entire set.

- Drag an overlay by its grip to dock it along an edge. Restore **Tools** for tool selection and **Tool Settings** for handle modes.

- Use **W** Move, **E** Rotate, **R** Scale, **T** Rect or **Y** Transform. Drag a shaft for one axis or a plane square for two.

![Pivot Individual · Center Shared · Local Rotated axes](./assets/controls.svg)

- **Pivot** uses the object's pivot. With several objects, Rotate turns each in place. **Center** rotates the selection around a shared center.

- **Local** aligns the handle to the active object's rotation. **Global** follows world axes even when the object is tilted.

- Changing either dropdown leaves the mesh origin intact. Inspector Position still uses parent space for a child Transform.
