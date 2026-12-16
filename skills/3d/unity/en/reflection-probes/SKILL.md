---
name: unity-reflection-probes
title: "Reflection Probe capture, influence and box projection"
description: "Separate the cubemap viewpoint from the influence box and distribute realtime updates."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Reflection Probe", "Cubemap", "Box Projection", "Time Slicing"]
sources:
  - title: "Unity 6 · Reflection Probe Inspector window reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/class-ReflectionProbe.html"
  - title: "Unity 6 · Place a Reflection Probe"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/UsingReflectionProbes.html"
---

# Reflection Probe capture, influence and box projection

**GameObject → Light → Reflection Probe**

Separate the cubemap viewpoint from the influence box and distribute realtime updates.

- Place the capture origin away from walls. **Culling Mask** filters what appears in the cubemap.

- Use **Edit Bounding Volume** to resize and offset the influence box. Moving the capture origin changes reflected perspective.

- **Baked** captures eligible static geometry with Bake. **Custom** accepts an assigned cubemap. **Realtime** uses Refresh Mode to schedule updates.

![Capture Viewpoint · Bounds Influence · Box Projection Parallax](./assets/controls.svg)

- For **Every Frame**, Time Slicing spreads work across frames. Doubling **Resolution** quadruples pixels on each of six faces.

- Enable **Box Projection** on supported pipelines and the probe to approximate parallax in box-like spaces. Fit bounds to the reflecting enclosure.

- With blending supported, tune **Blend Distance** near overlaps and **Importance** to prioritize probes. Inspect a glossy receiver while crossing the boundary.
