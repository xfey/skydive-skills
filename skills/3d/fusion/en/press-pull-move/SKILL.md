---
name: fusion-press-pull-move
title: "Press Pull, Offset Face and Move/Copy targets"
description: "Predict which command Q invokes and choose a face, body or component transform."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Press Pull", "Offset Face", "Move/Copy"]
sources:
  - title: "Autodesk Fusion · Create solids with Press Pull"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-02F9ADA3-7556-42A9-8AD1-552728D537AB.htm"
  - title: "Autodesk Fusion · Offset faces"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-OFFSET-FACES.htm"
  - title: "Autodesk Fusion · Move/Copy reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-FFD25CD3-0707-429E-B0E6-B7F9984CDC4C.htm"
  - title: "Autodesk Fusion · Fusion keyboard shortcuts reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# Press Pull, Offset Face and Move/Copy targets

**Q** runs **Solid → Modify → Press Pull**. The selected geometry determines which dimensions appear.

- Pick a closed sketch region for **Extrude**, an eligible solid edge for **Fillet** or a face for **Offset Face**. Inspect the highlighted tangent chain before setting distance.

- **Modify → Offset Face** moves a surface along its normals. A radial offset of 1 mm on a cylinder changes diameter by 2 mm. Translating the cylinder preserves its diameter.

![Press Pull by selection](./assets/controls.svg)

- **M** opens **Move/Copy**. **Faces** reshapes the solid. **Bodies** moves geometry within its component. **Components** positions the occurrence, including its local origin.

- **Free Move** has no parameter-table values. Use **Translate** for distances in component or design coordinates, **Rotate** for an axis and angle or **Point to Point** to match locations. **Create Copy** retains the source.
