---
name: rhino-network-patch
title: "Curve networks and flexible Patch fitting"
description: "Fit an ordered UV network or approximate unordered curves and point samples."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["NetworkSrf", "Patch", "Curve Network", "Stiffness", "Tolerance"]
sources:
  - title: "McNeel · Rhino 8 · NetworkSrf"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/networksrf.htm"
  - title: "McNeel · Rhino 8 · Patch"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/patch.htm"
---

# Curve networks and flexible Patch fitting

**Surface → Curve Network** (`_NetworkSrf`) expects two families. Every member crosses all members of the other family and none of its own.

- Use **NoAutoSort** to pick the families separately. **Edge curves** and **Interior curves** have independent fitting tolerances. Relax interior tolerance if noisy sections pull the surface away from its boundary.

- Under **Edge matching**, map A/B/C/D to the highlighted sides. For adjacent surface edges choose Position, Tangency or Curvature. An isolated curve provides no adjoining surface normal.

![Curve networks and flexible Patch fitting · NetworkSrf / Patch](./assets/controls.svg)

- **Patch** (`_Patch`) samples curves and points. Smaller **Sample point spacing** gives more samples. More U/V spans permit local bending, greater **Stiffness** resists it.

- Choose a **Starting surface** to bias the shape and increase its pull to stay closer. **Automatic trim** searches for an outer loop. Preview its boundary before accepting.
