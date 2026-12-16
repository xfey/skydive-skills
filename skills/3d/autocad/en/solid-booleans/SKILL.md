---
name: autocad-solid-booleans
title: "Solid Boolean operations and slicing"
description: "Retain combined, remaining or shared volume and split a solid by a plane."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Boolean Operations", "UNION", "UNI", "SU", "IN", "SL", "SUBTRACT", "INTERSECT", "SLICE"]
sources:
  - title: "AutoCAD · UNION (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-C38426A3-B4CA-4788-A6B9-F132DD705CA0.htm"
  - title: "AutoCAD · SUBTRACT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-14872FC1-8827-4D3B-978E-20936F9A78E5.htm"
  - title: "AutoCAD · INTERSECT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-904008EB-D92A-4B69-B79F-6C3A033DB3DF.htm"
  - title: "AutoCAD · SLICE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-27593C5E-4B89-41F2-872B-927D69517CBF.htm"
  - title: "AutoCAD for Mac · SLICE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-27593C5E-4B89-41F2-872B-927D69517CBF.htm"
---

# Solid Boolean operations and slicing

Use Windows **Solid → Boolean** in the 3D Modeling workspace or Mac **Modify → Solid Editing** for solid operations. Inspect an oblique view to distinguish volume overlap from a projected crossing.

- `UNION` (`UNI`) combines selected solids into a composite. Disjoint portions can belong to the same resulting object.

- `SUBTRACT` (`SU`) → select the solids to keep → **Enter** → select cutters → **Enter**. The second set is consumed. Reversing sets changes the result.

![UNION / A ∪ B · SUBTRACT / A − B · INTERSECT / A ∩ B](./assets/controls.svg)

- `INTERSECT` (`IN`) retains only volume common to the selected solids. Mere face contact produces no shared solid volume. Coplanar regions support equivalent area operations.

- `SLICE` (`SL`, Mac **Modify → 3D Operations → Slice**) takes a cutting plane from three points, a principal plane or a planar object. Pick the side to retain or choose **Both sides**.
