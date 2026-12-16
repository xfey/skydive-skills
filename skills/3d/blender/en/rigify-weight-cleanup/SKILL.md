---
name: blender-rigify-weight-cleanup
title: "Rigify metarigs, automatic weights and deform group normalization"
description: "Fit rest bones, parent to the generated armature and normalize only the groups that deform the mesh."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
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

# Rigify metarigs, automatic weights and deform group normalization

The metarig defines rest placement. The generated rig supplies pose controls and deform bones.

- Enable **Rigify** under `Edit → Preferences → Add-ons`. In Object Mode use **Shift+A → Armature → Rigify Meta-Rigs** to add a suitable metarig. Apply mesh and armature scale before binding.

- Fit joint centers in **Edit Mode** with a slight bend for IK. In Object Mode open Armature Data and click **Generate Rig**. Hide the metarig.

- Select the mesh, Shift-select the generated rig last and use **Ctrl+P → With Automatic Weights**. The Armature modifier should target the generated rig.

![Binding order · Fit metarig / Edit Mode · Generate rig / Object Mode · Mesh → rig / Ctrl+P](./assets/setup-stack.svg)

- Pose a control across its range in Pose Mode. On the mesh select the corresponding **DEF-** vertex group to inspect the deformation.

- Enable **Weight Paint → Options → Auto Normalize**. Paint weight **0** to remove stray influence. Smooth transitions over adjacent edge loops at low strength.

- Run **Weights → Normalize All** with **Subset → Deform Pose Bones** and **Lock Active** off. Locked groups reserve their share of the total weight of 1.

![Weight transition · Abrupt weighting · Blended rings](./assets/result-weights.svg)
