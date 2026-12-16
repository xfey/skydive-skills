---
name: blender-rigify-weight-cleanup
title: "Bind a Rigify character and clean elbow weights"
description: "Fit a metarig, bind to the generated rig and normalize painted deform groups at a bent joint."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Rigify", "armature", "automatic weights", "Weight Paint", "skinning"]
sources:
  - title: "Blender 4.5 · Basic Usage"
    url: "https://docs.blender.org/manual/en/4.5/addons/rigging/rigify/basics.html"
  - title: "Blender 4.5 · Armature Deform Parent"
    url: "https://docs.blender.org/manual/en/4.5/animation/armatures/skinning/parenting.html"
  - title: "Blender 4.5 · Editing Weight Paint"
    url: "https://docs.blender.org/manual/en/4.5/sculpt_paint/weight_paint/editing.html"
  - title: "Blender 4.5 · Options"
    url: "https://docs.blender.org/manual/en/4.5/sculpt_paint/weight_paint/tool_settings/options.html"
  - title: "Grant Abbitt · Blender Character Creator for Video Games"
    url: "https://www.gamedev.tv/courses/blender4-character-creator"
---

# Bind a Rigify character and clean elbow weights

Work with a neutral mesh and slightly bent elbows. The bend gives the IK chain a preferred direction.

1. Enable **Rigify** under `Edit → Preferences → Add-ons`. In Object Mode press **F3** and search **Human** to add the human metarig. Apply mesh and armature scale before binding.
2. Fit the metarig in **Edit Mode**, checking elbow centers in front and side views. In Object Mode open Armature Data and click **Generate Rig**. Hide the metarig.
3. Select the body, Shift-select the generated **rig** last and press **Ctrl+P → With Automatic Weights**. Confirm the mesh’s Armature modifier targets **rig**.

![Binding order · Fit metarig / Edit Mode · Generate rig / Object Mode · Body → rig / Ctrl+P](./assets/setup-stack.svg)

4. In Pose Mode use the arm control to bend the elbow about **90°**. Select the mesh in Object Mode. In its vertex groups find the **DEF-forearm** group on the affected side.
5. Enter **Weight Paint → Options → Auto Normalize**. Remove forearm influence leaking onto the torso with weight **0**, then smooth the joint over two or three edge rings at low strength.
6. Use `Weights → Normalize All` with **Subset → Deform Pose Bones**, **Lock Active** off. Bend and straighten again. For a collapsed inner elbow, restore some upper-arm weight on the crease.

![Elbow transition · Abrupt weighting · Blended rings](./assets/result-weights.svg)
