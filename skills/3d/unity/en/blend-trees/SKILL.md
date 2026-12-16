---
name: unity-blend-trees
title: "Blend Tree thresholds and 2D motion fields"
description: "Place motions along a numeric axis or a two-parameter plane and preview interpolation weights."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Blend Tree", "1D", "2D Freeform Directional", "Cartesian"]
sources:
  - title: "Unity 6 · 1D Blending"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/BlendTree-1DBlending.html"
  - title: "Unity 6 · 2D Blending"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/BlendTree-2DBlending.html"
---

# Blend Tree thresholds and 2D motion fields

**Animator → Create State → From New Blend Tree**

Place motions along a numeric axis or a two-parameter plane and preview interpolation weights.

- Double-click the state and select the Blend Tree node. Create Float parameters in the Animator and select them in the Inspector.

- For **1D** use **+ → Add Motion Field** per clip. Disable **Automate Thresholds** for explicit thresholds or compute from clip speed.

- At input 3 between thresholds 2 and 6 the higher motion weighs (3−2)/(6−2) = 25%. Outside the range the end motion dominates.

![1D Thresholds · Directional Angle · speed · Cartesian X · Y](./assets/controls.svg)

- **2D Simple Directional** suits one motion per direction. **2D Freeform Directional** allows several speeds on a ray and needs one center motion at (0,0).

- Use **2D Freeform Cartesian** for distinct quantities such as speed and turning rate. Enter Pos X/Y or choose **Compute Positions** for compatible root motion.

- Drag the red preview point and inspect neighboring weights. Align cyclic contact phases using **Cycle Offset** to reduce sliding.
