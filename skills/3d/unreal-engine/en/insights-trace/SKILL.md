---
name: unreal-engine-insights-trace
title: "Capture an Unreal Insights trace and inspect timers"
description: "Record a short play interval and attribute a frame spike to nested events."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Unreal Insights", "Trace Store", "Timing Insights"]
sources:
  - title: "Epic Games · Trace Quick Start Guide in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/trace-quick-start-guide-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Unreal Insights Reference in Unreal Engine 5"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-insights-reference-in-unreal-engine-5?application_version=5.6"
  - title: "Epic Games · Timing Insights in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/timing-insights-in-unreal-engine?application_version=5.5"
---

# Capture an Unreal Insights trace and inspect timers

**Tools → Unreal Insights → Run Unreal Insights**

Record a short play interval and attribute a frame spike to nested events.

- In Session Browser locate the local Trace Store. In the editor status bar open the Trace menu and select the local trace server destination and channels.

- Start Trace or enter `Trace.Send localhost default,gpu` in the console with the local server running. Use `Trace.Status` to inspect connection and enabled channels.

- Run the relevant interval in PIE. Stop recording with **Stop Trace** or `Trace.Stop`. Double-click the session in Session Browser or open a saved .utrace file.

![Channels / Capture · Selection / Interval · Timers / Self time](./assets/controls.svg)

- In **Timing Insights** select a tall frame in Frames. Zoom to the interval and expand GameThread, RenderThread and GPU tracks where recorded.

- Drag a time selection across the ruler. In **Timers** compare Count, Inclusive Time and Exclusive Time. High exclusive time points to work outside child timers.
