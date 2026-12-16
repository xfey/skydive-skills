---
name: unreal-engine-dynamic-materials
title: "Drive a Dynamic Material Instance from Blueprint"
description: "Change a parameter on one mesh slot at runtime while other instances keep their defaults."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Dynamic Material Instance", "MID", "Set Vector Parameter Value"]
sources:
  - title: "Epic Games · Instanced Materials in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/instanced-materials-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Creating and Using Material Instances in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/creating-and-using-material-instances-in-unreal-engine?application_version=5.6"
---

# Drive a Dynamic Material Instance from Blueprint

**Actor Blueprint → Event Graph → drag from mesh component → Create Dynamic Material Instance**

Change a parameter on one mesh slot at runtime while other instances keep their defaults.

- In the source Material expose a named scalar, vector or texture parameter and apply the graph. Static switches require a compiled permutation.

- At BeginPlay call the **component** version of Create Dynamic Material Instance. Set **Element Index** to the zero-based material slot. An invalid slot returns no instance.

- Leave Source Material empty to use the current slot material or supply a parent explicitly. The component node assigns its result back to that slot.

![Parameter / Default · MID / Slot binding · Update / Local tint](./assets/controls.svg)

- Right-click Return Value → **Promote to Variable**. Reuse this MID reference on updates so each event edits the same instance.

- Drag from the reference → **Set Vector Parameter Value** or **Set Scalar Parameter Value**. Match Parameter Name exactly. Sharing this MID across slots synchronizes their changes.
