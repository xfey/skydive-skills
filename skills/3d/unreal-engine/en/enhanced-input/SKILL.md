---
name: unreal-engine-enhanced-input
title: "Enhanced Input actions, contexts and trigger states"
description: "Map device controls to typed Blueprint events and switch active mappings per local player."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Enhanced Input", "Input Action", "Mapping Context"]
sources:
  - title: "Epic Games · Enhanced Input in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/enhanced-input-in-unreal-engine?application_version=5.5"
---

# Enhanced Input actions, contexts and trigger states

**Content Browser → Add → Input → Input Action and Input Mapping Context**

Map device controls to typed Blueprint events and switch active mappings per local player.

- Set **Value Type** to Digital for a button, Axis1D for a scalar or Axis2D for paired directions. The action event exposes the matching value.

- Open the Mapping Context, add the action and expand its key rows. Use **Negate** to reverse a sign and **Swizzle Input Axis Values** to route X to Y.

- Modifiers transform values before triggers evaluate conditions. Add **Hold** and set Hold Time Threshold to require a sustained press.

![Key / Modifier · Context / Priority · Trigger / Event](./assets/controls.svg)

- In a local Player Controller's BeginPlay use **Enhanced Input Local Player Subsystem → Add Mapping Context**. Higher priority takes precedence for conflicting consuming actions.

- Add the Input Action event. Started begins evaluation, Triggered meets conditions, Completed follows triggering and Canceled ends an unfinished trigger. Remove Mapping Context to deactivate the set.
