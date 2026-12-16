---
name: fusion-mesh-convert
title: "Face groups and faceted or prismatic mesh conversion"
description: "Group mesh regions and choose a boundary representation that preserves facets or reconstructs larger faces."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Convert Mesh", "Generate Face Groups", "Prismatic"]
sources:
  - title: "Autodesk Fusion · Generate face groups on a mesh body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Mesh/files/MESH-GENERATE-FACE-GROUPS.htm"
  - title: "Autodesk Fusion · Convert a mesh body to a solid body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Mesh/files/MESH-CONVERT-TO-SOLID.htm"
  - title: "Autodesk Fusion · Repair a mesh body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Mesh/files/MESH-REPAIR.htm"
---

# Face groups and faceted or prismatic mesh conversion

In **Design → Mesh**, use **Prepare → Repair** to check closure. A watertight mesh can convert to a solid. An open mesh yields surfaces.

- **Prepare → Generate Face Groups** partitions the mesh. In **Fast**, tune **Angle Threshold** and **Minimum Face Group Size**. **Accurate** uses **Boundary Tolerance**.

- Align groups with intended faces before **Modify → Convert Mesh**. **Faceted** keeps a separate B-Rep face per mesh face, including internal diagonals on a plane.

![One planar mesh region](./assets/controls.svg)

- **Prismatic** merges groups into larger faces on mechanical geometry. If a single plane remains fragmented, refine the face groups and recalculate.

- **Operation → Parametric** retains upstream dependencies. **Base Feature** stores a conversion independent of later source changes.
