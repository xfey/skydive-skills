---
name: cinema-4d-surface-topology
title: "Connect, Thicken and Remesh"
description: "Weld coincident seams, add a shell and rebuild edge flow as separate live stages."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Connect", "Thicken", "Remesh"]
sources:
  - title: "Cinema 4D 2026 · Connect Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OCONNECTOR-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Thicken · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OSOLIDIFYGENERATOR-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Remesh · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OREMESH-ID_OBJECTPROPERTIES.html"
---

# Connect, Thicken and Remesh

Weld coincident seams, add a shell and rebuild edge flow as separate live stages.

- Place meshes under **Connect**. Enable Weld for coincident borders and raise Tolerance only enough to close the gap. Intersecting faces remain inside unless removed separately.

- Wrap Connect in **Thicken** using **⌥+Click** (Windows **Alt+Click**). Thickness sets separation, Position distributes it across the original surface. Check normals if the shell grows inward.

![Connect (Weld + Tolerance) → Thicken (Thickness) → Remesh (Polygon Count)](./assets/controls.svg)

- Use **Advanced** mode and Clamp around tight bends. Disable a cap when only the rim and one skin are needed. Subdivision adds segments across the rim.

- Make **Remesh** the outer parent. Choose Polygon Count for a target budget. Keep Creases or guide the flow with editable Flow Splines. Rebuilding changes point indices, so bind weights downstream.
