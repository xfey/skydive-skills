---
name: rhino-texture-mapping
title: "Mapping channels, projection widgets and UV islands"
description: "Place textures with projection primitives or edit seams and islands in UV space."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["ApplyPlanarMapping", "ApplyBoxMapping", "ApplyCylindricalMapping", "Unwrap", "UVEditor", "UV", "Mapping Channel"]
sources:
  - title: "McNeel · Rhino 8 · Texture mapping"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/properties/texturemapping.htm"
  - title: "McNeel · Rhino 8 · Materials"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/materials.htm"
---

# Mapping channels, projection widgets and UV islands

Select an object and open **Properties → Texture Mapping**. Match the mapping channel number to the texture used by the material.

- **Planar mapping** (`_ApplyPlanarMapping`) uses a rectangle, **Box mapping** (`_ApplyBoxMapping`) projects from box faces and **Cylindrical mapping** (`_ApplyCylindricalMapping`) wraps about an axis. Enable caps for end faces where applicable.

- Show the mapping widget to position, rotate or size the projection. **UVW Repeat** of U=2, V=1 tiles twice across U. Use **UVW Offset** to shift the pattern.

![Mapping channels, projection widgets and UV islands · Planar / Box / Cylindrical](./assets/controls.svg)

- For custom seams use **Unwrap** (`_Unwrap`). Pick edges where the render mesh should separate and choose Conformal, AngleBased or AsRigidAsPossible to flatten the islands.

- **UV Editor** (`_UVEditor`) edits texture meshes on the chosen channel. Move or rotate islands, pin vertices before re-unwrapping and pack meshes to reduce unused texture space.
