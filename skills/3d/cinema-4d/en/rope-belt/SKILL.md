---
name: cinema-4d-rope-belt
title: "Rope constraints, anchors and belt tags"
description: "Hold spline points in place or attach them to a moving surface while the remaining spans simulate."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Rope", "Fixed", "Rope Belt"]
sources:
  - title: "Cinema 4D 2026 · Rope · Tag properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/THAIRSPLINEDYNAMICS-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · Rope Belt Tag · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/THAIRCONSTRAINT-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · Belt Tag · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/BELTTAG-ID_TAGPROPERTIES.html"
---

# Rope constraints, anchors and belt tags

Hold spline points in place or attach them to a moving surface while the remaining spans simulate.

- Apply **Simulation Tags → Rope** to an editable spline. Distribute actual points along the curve. Display interpolation alone does not add simulated joints.

- Set Radius for collision clearance and Bendiness for curvature. Reduce Target Length below 100% to tighten the span. Match any Sweep profile to the simulated diameter.

![Rope (Radius + Length) · Fixed (Set endpoints) · Rope Belt (Object + Offset)](./assets/controls.svg)

- Select endpoints in Point mode and use **Fixed → Set**. Release removes selected anchors. For moving attachments add **Rope Belt**, link Object and press Set near the target.

- Adjust Influence for attachment strength and Offset for separation. Cloth uses the separate **Belt** tag with **Belt on** and Hover. Rebind after changing point order.
