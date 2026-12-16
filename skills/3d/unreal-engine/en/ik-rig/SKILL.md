---
name: unreal-engine-ik-rig
title: "IK Rig chains, roots and solver goals"
description: "Define functional bone ranges and end-effector targets for reusable motion."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["IK Rig", "Retarget Root", "IK Goals"]
sources:
  - title: "Epic Games · IK Rig in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-in-unreal-engine?application_version=5.5"
  - title: "Epic Games · IK Rig Animation Retargeting in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine?application_version=5.6"
---

# IK Rig chains, roots and solver goals

**Content Browser → Add → Animation → IK Rig**

Define functional bone ranges and end-effector targets for reusable motion.

- Pick the skeletal mesh and open the rig. Inspect **Hierarchy** and confirm the Preview Skeletal Mesh has the intended bone layout.

- Right-click the pelvis or comparable motion centre → **Set Retarget Root**. Configure the corresponding bone on both rigs for proportional motion.

- Select a continuous range of bones → right-click → **New Retarget Chain from Selected Bones**. Give corresponding chains consistent names. Start and end bones delimit the range even if bone counts differ.

![Hierarchy / Root · Chain / Start → end · Goal / End effector](./assets/controls.svg)

- For IK correction right-click an end bone → **New IK Goal**. Add a compatible solver in Solver Stack and assign its root and goal connections.

- Assign the goal in **IK Retargeting** for the appropriate chain. Move the goal in preview. Solver order matters when multiple solvers affect shared bones.
