---
name: cinema-4d-effector-follow-separate
title: "Inheritance, separation and target alignment"
description: "Transfer motion, resolve crowded centers and orient clones from their final positions."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["MoGraph", "Effector", "Inheritance", "Push Apart", "Target"]
sources:
  - title: "Cinema 4D 2026 · Inheritance · Effector"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OEINHERITANCE-MGINHERITANCEEFFECTOR_GROUPEFFECTOR.html"
  - title: "Cinema 4D 2026 · Target · Effector"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OETARGET-MGTARGETEFFECTOR_GROUPEFFECTOR.html"
  - title: "Cinema 4D 2026 · Push Apart · Effector"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OEPUSHAPART-MGPUSHAPARTEFFECTOR_GROUPEFFECTOR.html"
---

# Inheritance, separation and target alignment

Transfer motion, resolve crowded centers and orient clones from their final positions.

- Add **MoGraph → Effector → Inheritance** and link its Object. **Direct** reads the reference transform. **Animation** uses its recorded motion. Offset the start per clone with Step Gap.

- For a second MoGraph distribution use **Morph Motion Object**. Match counts and inspect clone order since the correspondence follows indices.

![Inheritance (Step Gap) → Push Apart (Radius × 2) → Target (Local Z)](./assets/controls.svg)

- Put **Push Apart** after position changes. At unit scale Radius 10 cm tests pairs against 20 cm separation. Raise Iterations in crowded regions or use Scale Apart to shrink overlaps.

- Place **Target** last and link the target object. Local Z points toward it. Use camera targeting for view-facing clones. A later position change can invalidate the aim.
