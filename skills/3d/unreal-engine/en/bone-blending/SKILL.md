---
name: unreal-engine-bone-blending
title: "Layered Blend per Bone and montage slots"
description: "Limit a slot animation to a bone branch while preserving the base pose elsewhere."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Layered Blend per Bone", "Slot", "Branch Filter"]
sources:
  - title: "Epic Games · Using Layered Animations in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/using-layered-animations-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Animation Montage Editor in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-montage-editor-in-unreal-engine?application_version=5.6"
---

# Layered Blend per Bone and montage slots

**Animation Blueprint → AnimGraph → Layered blend per bone**

Limit a slot animation to a bone branch while preserving the base pose elsewhere.

- Cache a state machine output with **Save Cached Pose**. Connect a Use Cached Pose node to **Base Pose**.

- Feed the same cached pose through **Slot** to **Blend Poses 0**. Set Slot Name to match the Montage slot. Connect the blended result to Output Pose.

- Set Blend Mode to **Branch Filter**. Under Layer Setup → 0 → Branch Filters add the first bone of the affected subtree.

![Cached pose / Split · Branch / Descendants · Slot / Overlay](./assets/controls.svg)

- **Blend Depth** 1 gives the branch full weight immediately. Larger positive depths ramp in over descendants. **Blend Weights** scales the entire layer.

- Try **Mesh Space Rotation Blend** if inherited parent rotation twists the boundary. Later pose inputs can override earlier inputs on overlapping bones.
