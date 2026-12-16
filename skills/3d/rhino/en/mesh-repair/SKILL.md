---
name: rhino-mesh-repair
title: "Mesh repair, normals and mesh Booleans"
description: "Resolve mesh defects by category and select a Boolean that returns mesh parts."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["MeshRepair", "MeshBooleanUnion", "MeshBooleanDifference", "MeshBooleanIntersection", "MeshBooleanSplit", "ShowEdges", "Mesh Booleans", "Normals"]
sources:
  - title: "McNeel · Rhino 8 · MeshRepair"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/meshrepair.htm"
  - title: "McNeel · Rhino 8 · MeshBooleanUnion"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/meshboolean_commands.htm"
  - title: "McNeel · Rhino 8 · ShowEdges"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/showedges.htm"
---

# Mesh repair, normals and mesh Booleans

Open the **Mesh Repair** panel (`_MeshRepair`), select the mesh and click **Check Mesh**. Error counts separate face problems from connectivity problems.

- Remove duplicate or degenerate faces. For a non-manifold edge inspect incident faces before removing extras. Use **Align Vertices** for close vertices and **Match Edges** along mismatched seams.

- Click **Repair → Next** for advanced tools. Use **Fill Hole** on a selected rim or patch a single face. **Fill All Holes** also closes intentional boundaries. **Unify Mesh Normals** makes neighboring windings consistent.

![Mesh repair, normals and mesh Booleans · Naked rim / Patch / Normals](./assets/controls.svg)

- Under **Mesh → Boolean**, `_MeshBooleanUnion` combines volumes. For `_MeshBooleanDifference` select the receiving set first, then cutters.

- Use `_MeshBooleanIntersection` for common material or `_MeshBooleanSplit` for separate mesh parts. Inspect new seams with `_ShowEdges` and repeat the mesh check.
