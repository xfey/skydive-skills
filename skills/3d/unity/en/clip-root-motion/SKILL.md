---
name: unity-clip-root-motion
title: "Imported clip ranges, looping and root motion"
description: "Split imported takes and decide which motion stays in the pose or drives the scene Transform."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["FBX", "Loop Pose", "Root Transform", "Apply Root Motion"]
sources:
  - title: "Unity 6 · Animation tab"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/class-AnimationClip.html"
  - title: "Unity 6 · How Root Motion works"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/RootMotion.html"
---

# Imported clip ranges, looping and root motion

**Project → FBX → Inspector → Animation**

Split imported takes and decide which motion stays in the pose or drives the scene Transform.

- Enable **Import Animation**. In Clips use **+**, choose the source take, name each range and adjust Start and End frames.

- Preview the trimmed range. Enable **Loop Time** for repetition. Use the loop indicators to find compatible start and end poses.

- **Loop Pose** distributes the remaining pose difference over the cycle after root motion extraction. Large mismatches still cause sliding.

![Start · End Clip range · Loop Pose Close cycle · XZ Root travel](./assets/controls.svg)

- Under **Root Transform Rotation**, **Position (Y)** and **Position (XZ)**, **Bake Into Pose** keeps the respective channel in the pose, suppressing its root delta.

- For grounded Humanoid movement use Y **Based Upon → Feet** where available. Leave XZ unbaked for authored travel or bake it for in-place playback.

- Click **Apply**. On the scene **Animator**, enable **Apply Root Motion** to transfer extracted deltas to the GameObject during playback.
