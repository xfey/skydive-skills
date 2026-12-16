---
name: unity-memory-snapshots
title: "Memory Profiler snapshot comparison and references"
description: "Compare retained object counts and sizes between equivalent Player states and trace ownership."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Memory Profiler", "Snapshots", "Unity Objects", "References"]
sources:
  - title: "Memory Profiler 1.1 · Capture and import snapshots"
    url: "https://docs.unity3d.com/Packages/com.unity.memoryprofiler@1.1/manual/snapshot-capture.html"
  - title: "Memory Profiler 1.1 · Compare two snapshots"
    url: "https://docs.unity3d.com/Packages/com.unity.memoryprofiler@1.1/manual/snapshots-comparison.html"
  - title: "Memory Profiler 1.1 · References panel reference"
    url: "https://docs.unity3d.com/Packages/com.unity.memoryprofiler@1.1/manual/references-component.html"
---

# Memory Profiler snapshot comparison and references

**Window → Analysis → Memory Profiler**

Compare retained object counts and sizes between equivalent Player states and trace ownership.

- Install the Memory Profiler package through Package Manager. In **Attach to Player** choose the connected Development Player or Editor.

- Capture a settled baseline with **Capture**. Keep capture options and target consistent. Editor snapshots include Editor-owned objects and caches.

- Repeat a load and unload cycle, return to the baseline state and capture again. Capturing pauses execution and needs temporary memory.

![A Baseline · B − A Size · count · References Incoming owners](./assets/controls.svg)

- Open **Snapshots → Compare Snapshots**. Assign the baseline to A and later capture to B. Inspect Unity Objects by type and sort size or count differences.

- Open the later snapshot alone. Select a growing object and inspect **References → Referenced By** for incoming owners versus outgoing references.

- Compare another cycle. A one-time cache increase can plateau. Repeated growth in live instances with the same owner deserves investigation.
