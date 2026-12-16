---
name: unity-sub-state-machines
title: "Animator sub-state machines, Entry and Exit routes"
description: "Group state clusters while preserving conditional entry and parent-level exit routes."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Animator", "Sub-State Machine", "Entry", "Exit", "Any State"]
sources:
  - title: "Unity 6 · Sub-State Machines"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/NestedStateMachines.html"
  - title: "Unity 6 · State Machine Transitions"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/StateMachineTransitions.html"
---

# Animator sub-state machines, Entry and Exit routes

**Animator → right-click canvas → Create Sub-State Machine**

Group state clusters while preserving conditional entry and parent-level exit routes.

- Name the node and double-click it. Follow the breadcrumb above the graph to return to its parent.

- Drag clips onto the inner canvas. Right-click a state and choose **Set as Layer Default State** where available to set the orange default.

- Right-click **Entry → Make Transition** and choose a state. Select this route to add parameter conditions. The default remains a fallback.

![Entry Condition · Sub-State Inner states · Exit Parent routes](./assets/controls.svg)

- From a parent state make a transition to the group. Target the machine to evaluate Entry rules or select a specific child to enter directly.

- Connect inner states to **Exit** and create outgoing state machine transitions at the parent level. Conditions there decide which outer route to take.

- Use an **Any State** transition at the layer root for a shared interrupt. Disable **Can Transition To Self** if repeated conditions keep restarting its destination.
