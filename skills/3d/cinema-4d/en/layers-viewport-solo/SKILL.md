---
name: cinema-4d-layers-viewport-solo
title: "Layer switches, viewport isolation and framing"
description: "Layer membership crosses hierarchies, while Viewport Solo can follow a selected branch."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Viewport Solo", "Hierarchy", "Layer Manager", "Frame Selected"]
sources:
  - title: "Cinema 4D 2026 · Keyboard Shortcuts"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Shortcuts.html"
  - title: "Cinema 4D 2026 · Viewport Solo Mode"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/52991.html"
  - title: "Cinema 4D 2026 · Layer Manager and Layer Concept"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/11074.html"
---

# Layer switches, viewport isolation and framing

Layer membership crosses hierarchies, while Viewport Solo can follow a selected branch.

- Open **Layer Manager** with **⇧F4**. Drag objects onto a layer to share visibility, lock and render switches. A parent assignment alone does not assign every child.

- Use the layer’s Solo column to isolate members. Its render switch and viewport switch are independent. Lock prevents editing while leaving geometry visible.

![Hierarchy (Include children) · Layer Manager (⇧F4) · Frame Selected (S)](./assets/controls.svg)

- For temporary isolation use **⇧C → Viewport Solo**. Enable **Hierarchy** for children and **Automatic** to follow each new selection. Disable Automatic to edit inside a fixed visible set. Rendering is unaffected.

- Press **S** over a viewport to frame selected elements, **H** to frame all geometry. Over Object Manager **S** scrolls to the first active row.
