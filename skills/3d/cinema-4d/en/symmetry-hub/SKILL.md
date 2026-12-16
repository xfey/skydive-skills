---
name: cinema-4d-symmetry-hub
title: "Modeling symmetry and generated copies"
description: "Choose between editing existing counterparts and generating geometry from a source side."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Symmetry Hub", "Planar", "Radial", "Weld"]
sources:
  - title: "Cinema 4D 2026 · Symmetry"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Symmetry.html"
  - title: "Cinema 4D 2026 · Symmetry Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OSYMMETRYGENERATOR-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Keyboard Shortcuts"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Shortcuts.html"
---

# Modeling symmetry and generated copies

Choose between editing existing counterparts and generating geometry from a source side.

- Toggle the **Symmetry Hub** with **⌥W** (Windows **Alt+W**). In Planar mode set X, Y or Z and choose object, world or workplane space. Display the planes to locate the mirror.

- **Topology** matches connectivity across an asymmetric pose. **Radial** repeats edits around an axis. Eight slices place copies 45° apart.

![Planar (⌥W · Alt+W) · Radial (360° ÷ 8) · Weld (Tolerance)](./assets/controls.svg)

- To build the missing half use **⌥+Click** (Windows **Alt+Click**) on the Symmetry generator. Choose the source direction, e.g. +X to −X. **Cut Along Plane** trims crossing faces.

- Enable **Weld** and set tolerance below the spacing of unrelated points. **Copy to Hub** and **Paste from Hub** transfer the plane settings between the generator and modeling tools.
