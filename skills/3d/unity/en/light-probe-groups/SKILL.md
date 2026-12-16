---
name: unity-light-probe-groups
title: "Light Probe Group placement and interpolation"
description: "Enclose moving receivers in a three-dimensional probe hull and stabilize the sampling point."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Light Probe Group", "Blend Probes", "Anchor Override"]
sources:
  - title: "Unity 6 · Place Light Probes with the Editor"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/class-LightProbeGroup.html"
  - title: "Unity 6 · Set a GameObject to use light from Light Probes"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/LightProbes-MeshRenderer.html"
---

# Light Probe Group placement and interpolation

**GameObject → Light → Light Probe Group**

Enclose moving receivers in a three-dimensional probe hull and stabilize the sampling point.

- Use the Light Probe Group system when the pipeline offers a choice. Select **Edit Light Probes** in the component.

- Select probe points in Scene and use **W** to move them. **Duplicate Selected** creates another row or height layer.

- Place samples above and below the receiver path. Four non-coplanar points define a tetrahedron for interpolation. One flat sheet cannot enclose a volume.

![Layers Multiple heights · Blend Probes Interpolate · Anchor Shared sample](./assets/controls.svg)

- Increase density at lighting transitions and keep samples out of walls. Use fewer in evenly lit space.

- For a dynamic **Mesh Renderer → Probes → Light Probes**, choose **Blend Probes**. The default sample point follows the bounds center.

- Assign the same **Anchor Override** Transform to related renderers to avoid mismatched samples. Rebuild with **Window → Rendering → Lighting → Generate Lighting**.
