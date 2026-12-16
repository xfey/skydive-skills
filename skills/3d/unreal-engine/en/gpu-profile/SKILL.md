---
name: unreal-engine-gpu-profile
title: "GPU Visualizer and UE 5.6 GPU profiling"
description: "Capture a single GPU frame and interpret hierarchical or asynchronous pass timing."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["GPU Visualizer", "ProfileGPU", "GPU Profiler 2.0"]
sources:
  - title: "Epic Games · Unreal Engine 5.6 Release Notes"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-5-6-release-notes?application_version=5.6"
  - title: "Epic Games · Stat Commands in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/stat-commands-in-unreal-engine?application_version=5.5"
---

# GPU Visualizer and UE 5.6 GPU profiling

**Focused viewport → ⇧⌘, (Ctrl+Shift+,) or console → ProfileGPU**

Capture a single GPU frame and interpret hierarchical or asynchronous pass timing.

- Run `stat gpu` first to find a representative frame. Use `ProfileGPU` with a supported rendering backend and GPU timestamps enabled.

- In builds with **GPU Visualizer**, expand the captured frame tree. Select a bar to locate passes such as BasePass, ShadowDepths or PostProcessing.

- A parent's inclusive duration contains its nested passes. Compare sibling costs and drill into the largest contributor to avoid counting children twice.

![Capture / Frame · Expand / Pass tree · Queues / Overlap](./assets/controls.svg)

- UE 5.6 introduced **GPU Profiler 2.0**. Check **Output Log** for the ProfileGPU report when the old popup is absent. Use Timing Insights for the GPU timeline.

- Compare graphics and async compute lanes at matching timestamps. Simultaneous passes overlap. A fence wait can leave a queue idle while the other is busy.
