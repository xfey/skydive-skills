---
name: cinema-4d-deformer-order
title: "Deformer scope, cage alignment and order"
description: "Sibling deformers process the parent’s points in Object Manager order."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Object Manager", "Bend", "Twist"]
sources:
  - title: "Cinema 4D 2026 · Deformer"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/5460.html"
  - title: "Cinema 4D 2026 · Bend Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OBEND-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Twist Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OTWIST-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · FFD Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFFD-ID_OBJECTPROPERTIES.html"
---

# Deformer scope, cage alignment and order

Sibling deformers process the parent’s points in Object Manager order.

- Select the mesh and **⇧+Click** Bend. **Fit to Parent** sizes the cage. Rotate its local Y direction along the span and add mesh segments along that direction.

- **Limited** confines bending to the cage length with straight extensions. **Within Box** affects only inside points. **Unlimited** continues the bend beyond the cage.

![Object Manager (Top → bottom) → Bend (Local axis) → Twist (Deformed input)](./assets/controls.svg)

- Put Twist below Bend at the same indentation to twist the bent result. Reverse the rows for the opposite order. A deformer under a Null affects the meshes in that branch.

- For local reshaping fit an **FFD** around the mesh, switch to Point mode and move lattice points. Cage divisions supply handles. Mesh divisions determine how finely the result can bend.
