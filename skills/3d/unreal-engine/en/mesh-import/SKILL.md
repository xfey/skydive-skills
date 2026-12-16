---
name: unreal-engine-mesh-import
title: "Interchange pipelines and FBX import options"
description: "Control mesh splitting, shading and skeleton reuse at import and reimport."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Interchange", "FBX", "Reimport"]
sources:
  - title: "Epic Games · Importing Assets Using Interchange in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/importing-assets-using-interchange-in-unreal-engine?application_version=5.5"
  - title: "Epic Games · FBX Import Options Reference in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/fbx-import-options-reference-in-unreal-engine?application_version=5.6"
---

# Interchange pipelines and FBX import options

**Content Browser → Import → select FBX → Open**

Control mesh splitting, shading and skeleton reuse at import and reimport.

- The active importer determines the dialog. In **Interchange Pipeline Configuration** select a pipeline in the stack and expand its mesh, material and animation categories.

- In FBX Import Options choose static or skeletal import. **Combine Meshes** joins static objects into one asset. Leave it off to address them separately.

- **Import Normals and Tangents** preserves authored shading. **Compute Normals** rebuilds it. A scale of 1 expects correctly converted centimetre units.

![Pipeline / Options · Mesh / Normals · Reimport / Keep links](./assets/controls.svg)

- For animation-only FBX choose the compatible **Skeleton**, disable Import Mesh and enable Import Animations. Inspect the imported frame range.

- Use **Reimport** on the existing asset to preserve its references. Changed material slot names or skeleton hierarchy can still require remapping.
