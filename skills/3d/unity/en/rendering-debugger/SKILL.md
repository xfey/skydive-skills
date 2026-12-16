---
name: unity-rendering-debugger
title: "URP Rendering Debugger views and Game Stats"
description: "Isolate overdraw, material channels and lighting contributions while tracking frame counters."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Rendering Debugger", "Stats", "Overdraw", "Material Override"]
sources:
  - title: "Unity 6 · Rendering Debugger window reference for URP"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/urp/features/rendering-debugger-reference.html"
  - title: "Unity 6 · Rendering Statistics window reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/RenderingStatistics.html"
---

# URP Rendering Debugger views and Game Stats

**Game view → Stats**

Isolate overdraw, material channels and lighting contributions while tracking frame counters.

- Open Statistics at a fixed resolution. Read Batches, SetPass calls, Tris and Verts as quick rendering counters for this view.

- Compare the same camera and resolution. Editor FPS includes scheduling effects. Use Player profiling for target timings.

- Open **Window → Analysis → Rendering Debugger** in URP. **Display Stats** provides runtime counters in Play mode.

![Stats Frame counters · Overdraw Repeated pixels · Material Channel view](./assets/controls.svg)

- Use **Rendering → Overdraw** to highlight repeatedly shaded regions. Compare transparent and opaque contributions with the available filters.

- Under **Material → Material Override** select Albedo or Normal to isolate surface input. **Material Validation** flags values outside configured ranges.

- Use **Lighting** debug options to isolate lighting terms. Restore debug modes to **None** before comparing the final image or frame cost.
