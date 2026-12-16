---
name: unity-adaptive-probe-volumes
title: "Adaptive Probe Volumes, spacing and Baking Sets"
description: "Place adaptive irradiance samples, tune dense and sparse regions and bake multiple scenes together."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["URP", "APV", "Probe Spacing", "Baking Set"]
sources:
  - title: "Unity 6 · Use Adaptive Probe Volumes"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/urp/probevolumes-use.html"
  - title: "Unity 6 · Adaptive Probe Volumes panel reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/urp/probevolumes-lighting-panel-reference.html"
---

# Adaptive Probe Volumes, spacing and Baking Sets

**URP Asset → Lighting → Light Probe Lighting → Light Probe System**

Place adaptive irradiance samples, tune dense and sparse regions and bake multiple scenes together.

- Select **Adaptive Probe Volumes** on the active quality asset. This switches the pipeline away from Light Probe Groups.

- Choose **GameObject → Light → Adaptive Probe Volume**. **Global** covers the scene. Use **Local** and edit the box to constrain coverage.

- Set lights to Mixed or Baked. Mark geometry **Contribute Global Illumination**. Set probe-lit receivers to **Receive Global Illumination → Light Probes** where editable.

![Volume Coverage · Spacing Adaptive density · Baking Set Shared scenes](./assets/controls.svg)

- In **Window → Rendering → Lighting** enable Baked Global Illumination. Under **Adaptive Probe Volumes → Baking** choose Single Scene or a shared Baking Set for adjacent scenes.

- Reduce **Min Probe Spacing** for dense detail near geometry. **Max Probe Spacing** limits sparse regions. Halving spacing in all three axes can mean eight times the probes locally.

- Choose **Generate Lighting** or **Bake Probe Volumes** from its dropdown. Inspect distribution in **Window → Analysis → Rendering Debugger → Probe Volumes**.
