---
name: blender-ik-pole-target
title: "Inverse Kinematics chain length, pole targets and bend planes"
description: "Place an IK constraint on the end bone and stabilize its bend direction with a separate pole."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Inverse Kinematics", "IK", "Pole Target", "Chain Length"]
sources:
  - title: "Blender 4.5 · Inverse Kinematics Constraint"
    url: "https://docs.blender.org/manual/en/4.5/animation/constraints/tracking/ik_solver.html"
  - title: "Blender 4.5 · Inverse Kinematics"
    url: "https://docs.blender.org/manual/en/4.5/animation/armatures/bones/properties/inverse_kinematics.html"
---

# Inverse Kinematics chain length, pole targets and bend planes

The target positions the chain tip. The pole defines the bend plane about the root-to-target line.

- In armature Edit Mode give a two-bone chain a slight bend. Keep target and pole controls outside the solved hierarchy. In Pose Mode select the second bone.

- Use **Bone Constraints → Add Bone Constraint → Inverse Kinematics** or **Shift+I**. Set **Target** to the control object, or to the armature and a control bone.

- Enable **Use Tail** and set **Chain Length 2** to solve the owner and one parent. **0** includes all ancestors. Disable **Stretch** for fixed lengths.

![Pole offset from the chain axis](./assets/controls.svg)

- Set **Pole Target** beyond the middle joint in the intended bend direction. Adjust **Pole Angle** in 90° increments then fine-tune for bone roll. A pole on the chain axis gives no stable plane.

- IK evaluates after ordinary constraints on the chain regardless of list position. For post-IK processing copy the solved transforms to a separate chain with **Copy Transforms**.
