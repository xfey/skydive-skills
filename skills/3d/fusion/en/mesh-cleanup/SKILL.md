---
name: fusion-mesh-cleanup
title: "Mesh insertion, repair and face reduction"
description: "Set import units, repair topology and choose local editing, remeshing or simplification."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Insert Mesh", "Direct Edit", "Reduce", "Repair"]
sources:
  - title: "Autodesk Fusion · Insert a mesh body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Mesh/files/MESH-INSERT-MESH.htm"
  - title: "Autodesk Fusion · Repair a mesh body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Mesh/files/MESH-REPAIR.htm"
  - title: "Autodesk Fusion · Edit a mesh body directly"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Mesh/files/MESH-DIRECT-EDIT.htm"
  - title: "Autodesk Fusion · Remesh faces on a mesh body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Mesh/files/MESH-REMESH.htm"
  - title: "Autodesk Fusion · Reduce faces on a mesh body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Mesh/files/MESH-REDUCE.htm"
---

# Mesh insertion, repair and face reduction

**Design → Mesh → Create → Insert Mesh** loads a mesh body. Set **Unit Type** to the source units, especially for STL. A mismatch between inches and mm changes size by 25.4×.

- **Prepare → Repair** reports open boundaries, orientation and volume. Choose **Close Holes** for gaps or **Stitch and Remove** for disconnected fragments. Preview before using **Rebuild**, which can change shape.

- In parametric mode, **Modify → Direct Edit** opens the Mesh Selection Palette. Paint faces, expand to a connected region and use **Erase And Fill** locally. **Finish Direct Edit** groups edits in a mesh base feature.

![Changes to mesh topology](./assets/controls.svg)

- **Modify → Remesh** redistributes triangles. **Adaptive** concentrates faces in curved areas. **Uniform** targets consistent sizes. Preserve sharp edges and boundaries when they define the shape.

- **Modify → Reduce** by **Tolerance** to bound deviation, **Face Count** for a target budget or **Proportion** for a retained percentage. At 25% roughly one face in four remains.
