---
name: unreal-engine-frame-stats
title: "Frame budgets, thread times and rendering counters"
description: "Identify the limiting thread or GPU before drilling into individual passes."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["stat unit", "stat fps", "stat gpu", "stat rhi", "stat scenerendering"]
sources:
  - title: "Epic Games · Stat Commands in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/stat-commands-in-unreal-engine?application_version=5.5"
  - title: "Epic Games · Introduction to Performance Profiling and Configuration in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/introduction-to-performance-profiling-and-configuration-in-unreal-engine?application_version=5.6"
---

# Frame budgets, thread times and rendering counters

**Play viewport → console (~) or Window → Output Log → Cmd**

Identify the limiting thread or GPU before drilling into individual passes.

- Enter `stat fps` for throughput and `stat unit` for milliseconds. Budget = 1000 ÷ target fps. At 60 fps each frame has about 16.67 ms.

- Compare Frame to Game, Draw, RHIT and GPU. These stages overlap. A slow Game suggests gameplay work, Draw indicates render-thread pressure and GPU indicates device work.

- Use `stat gpu` for supported pass timings. Compare at equal resolution, camera and scalability. Frame caps and vertical sync can introduce waits.

![Unit / Milliseconds · GPU / Passes · RHI / Primitives](./assets/controls.svg)

- Use `stat rhi` for draw calls, primitives and resource counters. `stat scenerendering` breaks down scene rendering work and mesh draw statistics.

- Repeat a command to toggle its group off or use `stat none` to clear overlays. Keep viewport focus when sending commands during PIE.
