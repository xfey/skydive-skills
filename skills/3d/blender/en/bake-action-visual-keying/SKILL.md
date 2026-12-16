---
name: blender-bake-action-visual-keying
title: "Bake Action visual keying, frame step and constraint removal"
description: "Sample evaluated object or pose transforms into an action and prevent constraints from applying twice."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Bake Action", "Visual Keying", "Constraints", "Pose"]
sources:
  - title: "Blender 4.5 · Editing Strips"
    url: "https://docs.blender.org/manual/en/4.5/editors/nla/editing/strip.html"
  - title: "Blender 5.0 · Editing Strips"
    url: "https://docs.blender.org/manual/en/5.0/editors/nla/editing/strip.html"
  - title: "Blender 4.5 · Actions"
    url: "https://docs.blender.org/manual/en/4.5/animation/actions.html"
---

# Bake Action visual keying, frame step and constraint removal

Baking samples motion after drivers, parenting and constraints. It produces transform curves for the chosen channels.

- Select the objects in Object Mode or driven bones in Pose Mode. Use **Object → Animation → Bake Action** or **F3 → Bake Action**. In the NLA Editor use **Strip → Bake Action**.

- Set start and end frames and **Frame Step 1** for every frame. Step 2 halves sampling density and may miss short changes between samples.

- Choose **Pose** for bone channels or **Object** for object transforms. **Only Selected Bones** restricts pose baking. Include scale if stretch or parent scaling contributes.

![Sampling the same evaluated motion](./assets/controls.svg)

- Enable **Visual Keying** for constrained motion. **Clear Constraints** removes constraints from baked targets. Bake a duplicate when the procedural setup must remain editable.

- Use **Clear Parents** with visual keying for independent object motion. Leave **Overwrite Current Action** off to create a separate action. Muting a retained constraint prevents double application.
