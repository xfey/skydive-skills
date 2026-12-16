---
name: unity-frame-debugger
title: "Frame Debugger stepping and SRP batch breaks"
description: "Find the draw that changes a target and read the reason successive SRP batches split."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Frame Debugger", "SRP Batcher", "Draw Calls", "Shader Keywords"]
sources:
  - title: "Unity 6 · Debug a frame"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/FrameDebugger-debug.html"
  - title: "Unity 6 · Troubleshoot the SRP Batcher in URP"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/SRPBatcher-Profile.html"
---

# Frame Debugger stepping and SRP batch breaks

**Window → Analysis → Frame Debugger → Enable**

Find the draw that changes a target and read the reason successive SRP batches split.

- Select the Editor or a compatible connected Player. The event hierarchy captures rendering commands for one frame.

- Expand camera and pass groups. Move the event slider or step one event at a time. The displayed target shows the result through the selected event.

- Compare adjacent events around a visible change. In event details inspect render target, mesh, shader pass, keywords and bound textures where available.

![Step Event N → N+1 · SRP Batch Multiple draws · Break Variant change](./assets/controls.svg)

- With **SRP Batcher** active in URP expand the opaque pass and **RenderLoopNewBatcher.Draw** when present. Select an **SRP Batch**.

- Read the draw count and batch-break reason against the previous batch. Compare shader and keyword sets. Different variants can force a new batch.

- SRP batching reduces CPU state setup while retaining multiple draws. Click **Disable** to resume rendering and measure CPU cost separately in Profiler.
