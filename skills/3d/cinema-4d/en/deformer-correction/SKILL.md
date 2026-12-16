---
name: cinema-4d-deformer-correction
title: "Displacer, surface binding and point correction"
description: "Choose a texture, target surface, collider or hand-edited point offset to drive deformation."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Displacer", "Surface", "Correction"]
sources:
  - title: "Cinema 4D 2026 · Displacer Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_DISPLACER-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Surface Deformer"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OCASURFACEDEFORMER.html"
  - title: "Cinema 4D 2026 · Collision Deformer"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OCACOLLISIONDEFORMER.html"
  - title: "Cinema 4D 2026 · Correction Deformer"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OCACORRECTIONDEFORMER.html"
---

# Displacer, surface binding and point correction

Choose a texture, target surface, collider or hand-edited point offset to drive deformation.

- Select a subdivided mesh and **⇧+Click** Displacer. Load a shader in **Shading**. In centered intensity mode 50% gray is neutral, lighter and darker values push in opposite directions.

- For **Surface** link a UV-mapped target and initialize the binding in the rest pose. The attached geometry follows the target’s deformation. UV seams can split the mapping.

![Displacer (Shader → Height) · Surface (UV binding) · Correction (Last deformer)](./assets/controls.svg)

- Use **Collision → Colliders** to list contacting objects. Animate the contact and play from before the first intersection when evaluating recovery over time.

- Place **Correction** below other deformers. Select Correction itself, switch to Point mode and edit the evaluated primitive. Its parameters stay live. Changing segment counts can invalidate point correspondence.
