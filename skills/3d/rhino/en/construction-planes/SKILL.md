---
name: rhino-construction-planes
title: "Manual and automatic construction planes"
description: "Set a local XY frame and control when Auto CPlane follows selection."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["CPlane", "AutoAlignCPlane", "NamedCPlane", "3Point", "Surface"]
sources:
  - title: "McNeel · Rhino 8 · CPlane"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/cplane.htm"
  - title: "McNeel · Rhino 8 · NamedCPlane"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/namedcplane.htm"
---

# Manual and automatic construction planes

Open **Set CPlane** from the viewport title menu. The plane sets the grid origin, coordinate axes and drawing elevation in that view.

- In `_CPlane` use **Object** for an existing planar reference or **3Point** for origin, positive X and a point on the positive Y side. The third point defines a half-plane.

- **Surface** puts a tangent plane at the picked location. Use **Flip** to reverse the normal. **World → Top** restores the world XY plane.

![Manual and automatic construction planes · 3Point / Surface](./assets/controls.svg)

- Enable **Auto CPlane** (`_AutoAlignCPlane`) for a selected planar curve or face. Cycle **Object**, **World** and **View** with ⌘+R (Windows Ctrl+R).

- **Sticky** holds the previous planar reference between selections. **Locked** fixes the active frame with ⌘+1 (Windows Ctrl+1). Use **Named CPlanes** (`_NamedCPlane`) to save and restore it later.
