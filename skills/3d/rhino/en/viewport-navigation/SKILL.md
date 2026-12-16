---
name: rhino-viewport-navigation
title: "Viewport targets, orbit and named views"
description: "Control the orbit center and recall a camera without moving geometry."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["RotateView", "Pan", "Zoom", "NamedView", "NamedCPlane", "Orbit"]
sources:
  - title: "McNeel · Rhino 8 · RotateView"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/rotateview.htm"
  - title: "McNeel · Rhino 8 · Pan"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/pan.htm"
  - title: "McNeel · Rhino 8 · Zoom"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/zoom.htm"
  - title: "McNeel · Rhino 8 · NamedView"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/namedview.htm"
  - title: "McNeel · Rhino 8 · NamedCPlane"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/namedcplane.htm"
---

# Viewport targets, orbit and named views

The camera looks at a target point. Panning translates both together, while orbiting moves the camera around a center.

- Drag the right mouse button in Perspective to orbit (`_RotateView`). In a parallel view the same drag pans. Hold ⌘ (Windows Ctrl) during that drag to force rotation.

- Use **Shift + right-drag** to pan (`_Pan`) in Perspective. For a local orbit start over geometry with ⇧⌘ + right-drag (Windows Ctrl+Shift + right-drag).

![Viewport targets, orbit and named views · Pan / Orbit](./assets/controls.svg)

- Scroll to zoom. For a predictable pivot select geometry and run `_Zoom _Selected`. Use `_Zoom _Extents` to include all visible geometry.

- In **Named Views** (`_NamedView`), use **Save as**, then **Restore** into the active viewport or a floating viewport. Save the working grid separately with `_NamedCPlane`.
