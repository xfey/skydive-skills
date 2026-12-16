---
name: blender-fbx-scale-animation
title: "FBX unit scaling, axis conversion and armature baking"
description: "Coordinate scene units with receiver axes, deform-bone filtering and animation sampling."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["FBX", "Apply Unit", "Forward", "Armature", "Baked Animation"]
sources:
  - title: "Blender 4.5 · FBX"
    url: "https://docs.blender.org/manual/en/4.5/addons/import_export/scene_fbx.html"
  - title: "Blender 4.5 · FBX (Experimental)"
    url: "https://docs.blender.org/manual/en/4.5/files/import_export/fbx.html"
  - title: "Blender 5.0 · FBX"
    url: "https://docs.blender.org/manual/en/5.0/files/import_export/fbx.html"
---

# FBX unit scaling, axis conversion and armature baking

FBX can encode units in metadata and transforms. The importer’s interpretation determines whether conversion is needed.

- Choose **File → Export → FBX**. In **Transform** start at **Scale 1** with **Apply Unit**. **Apply Scalings** controls how unit and custom scale are split between object transforms and FBX metadata.

- For a Y-up receiver expecting negative Z forward choose **Forward −Z**, **Up Y**. Match the destination preset. Bone primary and secondary axes affect bone orientation separately.

- Under **Armature** enable **Only Deform Bones** to omit unrelated controls. Disable **Add Leaf Bones** if the receiver does not need endpoint bones. Required parent bones can still be exported.

![One unit conversion](./assets/controls.svg)

- For a single active take enable animation baking and disable **All Actions** and **NLA Strips**. Use **Sampling Rate 1**, **Simplify 0** for dense sampling of constrained motion.

- Use **File → Import → FBX**. The native importer was experimental in 4.5 and is standard in 5.0. Start at Scale 1. If 1 m returns as 100 m, remove duplicate centimeter conversion before changing rig scale.
