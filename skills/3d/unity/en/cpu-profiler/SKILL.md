---
name: unity-cpu-profiler
title: "CPU Timeline, Hierarchy and allocation call stacks"
description: "Read parallel samples in time order, then attribute total time, self time and allocations."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["CPU Usage", "Timeline", "Hierarchy", "Self ms", "GC.Alloc"]
sources:
  - title: "Unity 6 · CPU Usage Profiler module reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/ProfilerCPU.html"
  - title: "Unity 6 · Navigating the CPU Usage Profiler module"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/profiler-cpu-navigating.html"
---

# CPU Timeline, Hierarchy and allocation call stacks

**Window → Analysis → Profiler → CPU Usage**

Read parallel samples in time order, then attribute total time, self time and allocations.

- Select a recorded frame. At 60 fps the budget is about 16.67 ms, at 120 fps about 8.33 ms.

- Choose **Timeline** in the lower pane. Expand Main Thread, Render Thread and worker lanes. Horizontal width measures elapsed time, nesting shows child work.

- Select a marker and press **F** to frame it. Compare simultaneous lanes before blaming a wait marker. Parallel durations overlap and cannot simply be summed.

![Timeline Thread overlap · Hierarchy Inclusive cost · Self ms Exclude children](./assets/controls.svg)

- Switch to **Hierarchy** and choose a thread. Sort **Time ms** for inclusive cost or **Self ms** for work remaining after child calls.

- Use **Calls** to distinguish frequent small samples from one expensive invocation. **GC Alloc** counts managed bytes allocated in the frame.

- Enable **Call Stacks → GC.Alloc** before recording again. Select an allocation sample to inspect the captured stack without instrumenting every managed call.
