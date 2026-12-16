---
name: unreal-engine-ik-retarget
title: "IK Retargeter mapping, pose alignment and export"
description: "Transfer animation between skeletons with different joint counts and reference poses."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["IK Retargeter", "Chain Mapping", "Retarget Pose"]
sources:
  - title: "Epic Games · IK Rig Animation Retargeting in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · IK Rig in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-in-unreal-engine?application_version=5.5"
  - title: "Epic Games · IK Rig chain mapping · 5.4"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine?application_version=5.4"
---

# IK Retargeter mapping, pose alignment and export

**Content Browser → Add → Animation → IK Rig → IK Retargeter**

Transfer animation between skeletons with different joint counts and reference poses.

- Assign Source and Target IK Rig assets. Confirm each preview mesh and move Target Mesh Offset to separate the previews without changing exported motion.

- In the 5.4 **Chain Mapping** panel, run Auto-Map and inspect each target's Source Chain. In 5.6 select the relevant **Op Stack** operation to inspect its settings in Details. Correct left/right matches manually and leave unused chains unmapped.

- Choose the target **Retarget Pose**, create a pose and enter Edit mode. Rotate corresponding bones to reconcile A and T poses. Exit pose editing for playback.

![Map / Chains · Align / Retarget pose · Export / Sequences](./assets/controls.svg)

- Preview an animation from Asset Browser. Isolate FK rotation transfer and IK goal correction to diagnose twisting or contact drift. Check root translation scaling separately.

- Select clips → **Export Selected Animations**. Choose the destination and naming options. The exported Animation Sequences target the destination skeleton.
