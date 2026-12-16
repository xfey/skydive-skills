---
name: fusion-appearance-material
title: "Physical materials, appearance overrides and decals"
description: "Set physical properties, override the finish on selected faces and position an image across tangent faces."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Physical Material", "Appearance", "Decal"]
sources:
  - title: "Autodesk Fusion · Apply physical materials to components and bodies in a design"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-4897BAE8-65BB-48FA-B764-D3749B32F6B2.htm"
  - title: "Autodesk Fusion · Apply appearances to components, bodies, and faces in a design"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-D59206EC-875D-4890-8088-AD23E5364951.htm"
  - title: "Autodesk Fusion · Add a decal"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Render/files/GUID-390648E9-6F4D-40BF-AB5C-1E623841E9BE.htm"
  - title: "Autodesk Fusion · Fusion keyboard shortcuts reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# Physical materials, appearance overrides and decals

**Design → Modify → Physical Material** controls engineering properties. **Appearance** (**A**) controls shading and finish independently.

- Drag a library material onto a body or component. At fixed volume V, changing density ρ changes mass according to m = ρV. A visual override alone leaves mass unchanged.

- In **Render → Setup → Appearance**, set **Apply To** to **Bodies/Components** or **Faces**. Drag a swatch onto the target. A face assignment overrides the underlying finish.

![What each assignment affects](./assets/controls.svg)

- Edit a swatch under **In This Design** to change all uses of that appearance. Duplicate the swatch first for an independent finish.

- **Setup → Decal** inserts an image on a face. Adjust opacity, position, scale and flips. Enable **Chain Faces** to wrap it over connected tangent faces.
