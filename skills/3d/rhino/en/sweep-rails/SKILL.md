---
name: rhino-sweep-rails
title: "Sweep frames, two-rail scaling and slashes"
description: "Select a rail strategy and prevent unintended rotation or height changes."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Sweep1", "Sweep2", "NetworkSrf"]
sources:
  - title: "McNeel · Rhino 8 · Sweep1"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/sweep1.htm"
  - title: "McNeel · Rhino 8 · Sweep2"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/sweep2.htm"
  - title: "McNeel · Rhino 8 · NetworkSrf"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/networksrf.htm"
---

# Sweep frames, two-rail scaling and slashes

Rails run lengthwise. Select cross-sections in sequence with consistent ends or aligned seams. **ChainEdges** joins the rail selection across adjacent edges.

- In **Surface → Sweep 1 Rail** (`_Sweep1`), select one rail then sections. **Freeform** rotates each frame to maintain the section angle to the rail.

- **Roadlike** uses an axis to resolve rotation. Choose **Set axis** for a consistent up reference. A rail tangent parallel to that axis makes orientation ambiguous.

![Sweep frames, two-rail scaling and slashes · Sweep1 / Sweep2 / NetworkSrf](./assets/controls.svg)

- For **Sweep 2 Rails** (`_Sweep2`) select both rails before the sections. Snap section ends to corresponding rail edit points. Width follows rail spacing. Enable **Maintain height** to decouple height from that width scale.

- Use **Add Slash** to pair a point on each rail between profiles and correct drifting correspondence. For a complete crossing grid use **Curve Network** (`_NetworkSrf`).
