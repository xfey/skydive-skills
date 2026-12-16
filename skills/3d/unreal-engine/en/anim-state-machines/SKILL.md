---
name: unreal-engine-anim-state-machines
title: "Animation Blueprint states and transition rules"
description: "Route animation poses through states and control when they blend."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Animation Blueprint", "AnimGraph", "State Machine"]
sources:
  - title: "Epic Games · Animation Blueprints in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-blueprints-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · State Machines in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/state-machines-in-unreal-engine?application_version=5.6"
---

# Animation Blueprint states and transition rules

**Animation Blueprint → AnimGraph → right-click → State Machine**

Route animation poses through states and control when they blend.

- Create the Animation Blueprint for the target Skeleton. On the Skeletal Mesh Component set Animation Mode to **Use Animation Blueprint** and assign Anim Class.

- Use **Event Blueprint Update Animation** to refresh driving variables. For speed, read the owning pawn's velocity and take its planar vector length when the owner is valid.

- Wire the machine to **Output Pose**. Double-click it and connect Entry to the initial state. Inside each state connect a sequence or Blend Space player to its result.

![Entry / State · Rule / Boolean · Transition / Blend](./assets/controls.svg)

- Drag between states to create a transition. Double-click its arrow and feed **Can Enter Transition** a Boolean. Create a separate return rule with a different threshold to prevent oscillation.

- Select the transition to set blend duration and curve. Compile and choose a live Debug Object during Play to see active states and weights.
