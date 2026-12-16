---
name: cinema-4d-effector-index-time
title: "Step, Formula and Time by clone index"
description: "Drive the same transform by clone order, an expression or elapsed seconds."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["MoGraph", "Effector", "Step", "Formula", "Time"]
sources:
  - title: "Cinema 4D 2026 · Step · Effector"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OESTEP-ID_MG_BASEEFFECTOR_GROUPEFFECTOR.html"
  - title: "Cinema 4D 2026 · Formula · Effector"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OEFORMULA-ID_MG_BASEEFFECTOR_GROUPEFFECTOR.html"
  - title: "Cinema 4D 2026 · Time"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OETIME.html"
---

# Step, Formula and Time by clone index

Drive the same transform by clone order, an expression or elapsed seconds.

- Select the generator and choose **MoGraph → Effector → Step**. Set one channel in Parameter. Edit the **Spline** to map the first through last clone onto the effect range.

- Increase **Step Gap** for groups with equal transforms. Reordering the source or changing clone count redistributes the progression even if world positions stay similar.

![Step (First → Last) · Formula (sin(id × 0.5 + t)) · Time (90° × 2 s = 180°)](./assets/controls.svg)

- In **Formula**, id starts at 0, count is the number of clones and t is project time. Try `sin(id*0.5+t)`. The id multiplier sets phase spacing, the t multiplier sets speed.

- For constant motion use **Time**. At full strength a 90° heading parameter adds 90° per second. A stationary field at half weight halves the rate.
