---
name: unreal-engine-mesh-sockets
title: "Static mesh, skeleton and mesh-specific sockets"
description: "Choose where attachment transforms are stored and preview their local offsets."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Socket Manager", "Skeleton Tree", "Mesh Socket"]
sources:
  - title: "Epic Games · Using Sockets With Static Meshes in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/using-sockets-with-static-meshes-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Skeletal Mesh Sockets in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/skeletal-mesh-sockets-in-unreal-engine?application_version=5.6"
---

# Static mesh, skeleton and mesh-specific sockets

**Static Mesh Editor → Window → Socket Manager → Create Socket**

Choose where attachment transforms are stored and preview their local offsets.

- Name the static mesh socket and set Relative Location and Rotation against the mesh origin. Assign a **Preview Static Mesh** to check orientation.

- For a deforming mesh, open **Skeleton Tree**, right-click the driving bone → **Add Socket**. The offset is relative to that bone.

- Save the Skeleton to share the socket across compatible meshes. Right-click → **Create Mesh Socket** for a placement unique to one skeletal mesh.

![Mesh / Local origin · Bone / Inherited pose · Child / Relative offset](./assets/controls.svg)

- Use **Add Preview Asset** and scrub an animation. Preview attachments are editor aids and disappear in play.

- In a Blueprint parent the component to the mesh and choose **Parent Socket**. Zero the child's relative transform for an exact socket match.
