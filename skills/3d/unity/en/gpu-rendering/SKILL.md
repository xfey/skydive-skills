---
name: unity-gpu-rendering
title: "GPU Usage timing and Rendering module counters"
description: "Correlate GPU time with geometry and state changes while accounting for graphics API support."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["GPU Usage", "Rendering", "SetPass Calls", "Batches"]
sources:
  - title: "Unity 6 · GPU Usage Profiler module"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/ProfilerGPU.html"
  - title: "Unity 6 · Rendering Profiler module reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/ProfilerRendering.html"
---

# GPU Usage timing and Rendering module counters

**Window → Analysis → Profiler → Profiler Modules**

Correlate GPU time with geometry and state changes while accounting for graphics API support.

- Enable **GPU Usage** and **Rendering**, then record a new interval. Enabling GPU measurement adds overhead.

- Unity 6.0's GPU module lacks macOS Metal timing support. For supported Windows Direct3D 11 Players disable **Player Settings → Graphics Jobs** to collect timings.

- Select a frame in GPU Usage and expand expensive passes in its hierarchy. GPU execution may trail CPU submission by several frames.

![GPU Pass time · Batches Draw work · SetPass State changes](./assets/controls.svg)

- Compare **Rendering → Batches**, **SetPass Calls**, **Triangles** and **Vertices**. SetPass counts shader pass changes, while a batch represents submitted drawing work.

- Hold the camera fixed and reduce render resolution. A large GPU-time drop with similar geometry counts suggests pixel shading or bandwidth pressure.

- Compare CPU render-thread waits with graphics timing. Frame pacing and VSync can produce waits even when the GPU has spare capacity.
