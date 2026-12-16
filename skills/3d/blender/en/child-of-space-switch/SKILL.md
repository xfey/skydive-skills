---
name: blender-child-of-space-switch
title: "Child Of inverse offsets and animated space switching"
description: "Switch parents with keyed influence and compensate the owner pose to prevent a jump."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Child Of", "Set Inverse", "Influence", "Space Switching"]
sources:
  - title: "Blender 4.5 · Child Of Constraint"
    url: "https://docs.blender.org/manual/en/4.5/animation/constraints/relationship/child_of.html"
  - title: "Blender 4.5 · Stack"
    url: "https://docs.blender.org/manual/en/4.5/animation/constraints/interface/stack.html"
  - title: "Blender 4.5 · Editing Keyframes"
    url: "https://docs.blender.org/manual/en/4.5/animation/keyframes/editing.html"
---

# Child Of inverse offsets and animated space switching

Each Child Of stores its own inverse. Setting the new inverse cancels the target’s current transform, but cannot restore motion lost when another parent turns off.

- On an unparented object use **Object Constraints → Add Object Constraint → Child Of** for each target. Name the constraints A and B. Leave all transform channels enabled for full matrices.

- With other constraints at **Influence 0**, set A to **1**, assign its target and click **Set Inverse** at attachment. **Clear Inverse** removes this offset.

- At frame `f−1` key the owner transforms and both Influence sliders with **I** over each field, A = 1 and B = 0. At `f` copy the evaluated world pose to an independent reference before switching.

![Influence at the handoff](./assets/controls.svg)

- For example, use **Copy Transforms** on an unparented empty targeting the owner and apply that constraint from its menu. Set A to 0, match the owner to the frozen empty and key the compensated transforms.

- At `f` set B to 1, use **Set Inverse** on B and key both influences. In the Graph Editor use **T → Constant** for a hard switch. Inverse matrices are static, so use a fresh constraint for a different reattachment offset.
