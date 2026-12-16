---
name: rhino-curve-corners
title: "Radius fillets, two-distance chamfers and extensions"
description: "Choose the connecting geometry and control what happens to the source ends."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Fillet", "Chamfer", "Extend"]
sources:
  - title: "McNeel · Rhino 8 · Fillet"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/fillet.htm"
  - title: "McNeel · Rhino 8 · Chamfer"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/chamfer.htm"
  - title: "McNeel · Rhino 8 · Extend"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/extend.htm"
---

# Radius fillets, two-distance chamfers and extensions

Pick on the portions that should remain. The picks resolve which side of an intersection receives the corner.

- Use **Curve → Fillet Curves** (`_Fillet`) and set **Radius** before picking the second curve. The inserted arc is tangent to both. Radius 0 trims or extends to a sharp intersection.

- For **Chamfer Curves** (`_Chamfer`), **Distances** specifies a setback along each curve in selection order. Equal setbacks at a right angle give a 45° chamfer.

![Radius fillets, two-distance chamfers and extensions · Fillet / Chamfer / Extend](./assets/controls.svg)

- **Trim** controls removal of excess ends. **Join** controls whether the surviving pieces and connector form one polycurve.

- For an explicit boundary use **Extend Curve** (`_Extend`), select boundaries, finish selection and click near the end. **Line** continues tangentially, **Arc** extends by arc and **Smooth** continues smoothly.
