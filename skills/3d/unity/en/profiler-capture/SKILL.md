---
name: unity-profiler-capture
title: "Profiler targets, Editor overhead and Deep Profile"
description: "Capture representative Player frames and quantify the cost introduced by Editor instrumentation."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Profiler", "Play Mode", "EditorLoop", "Deep Profile", "Development Build"]
sources:
  - title: "Unity 6 · Collecting performance data"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/profiler-profiling-applications.html"
  - title: "Unity 6 · Play mode and Editor profile samples"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/profiler-play-edit-samples.html"
  - title: "Unity 6 · Instrument all function calls"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/profiler-deep-profiling.html"
---

# Profiler targets, Editor overhead and Deep Profile

**Window → Analysis → Profiler** · **⌘7** (Ctrl+7)

Capture representative Player frames and quantify the cost introduced by Editor instrumentation.

- Select **Play Mode** for the running game or **Editor** to include Editor activity such as Inspector repaints and asset imports.

- Toggle **Record**, reproduce the interval, then stop recording to keep frames from rolling out. Select a spike and a nearby normal frame.

- In CPU Usage compare **PlayerLoop** with **EditorLoop**. Play Mode shares the Editor process, so editor work can still affect frame duration.

![Editor Shared process · Player Target device · Deep Profile Managed calls](./assets/controls.svg)

- For a device capture choose **File → Build Profiles** and enable **Development Build** and **Autoconnect Profiler**, then **Build And Run**. Confirm the Player name in the target dropdown.

- **Deep Profile** instruments managed calls and increases CPU and memory use. For a Player enable **Deep Profiling Support** when building if required.

- Use deep capture for a short suspect interval. Repeat with it off on the same target for timing comparisons. Save captures from the toolbar.
