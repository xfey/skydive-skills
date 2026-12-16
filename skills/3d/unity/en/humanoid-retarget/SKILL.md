---
name: unity-humanoid-retarget
title: "Humanoid Avatar mapping and retargeting"
description: "Validate each skeleton in a common pose and reuse an Animator Controller across proportions."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Humanoid", "Avatar", "Mapping", "Retargeting"]
sources:
  - title: "Unity 6 · Importing a model with humanoid animations"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/ConfiguringtheAvatar.html"
  - title: "Unity 6 · Retarget Humanoid animations"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/Retargeting.html"
---

# Humanoid Avatar mapping and retargeting

**FBX → Rig → Humanoid → Create From This Model → Apply**

Validate each skeleton in a common pose and reuse an Animator Controller across proportions.

- Click **Configure** to enter Avatar configuration. Save open scene edits if prompted.

- In **Mapping**, use **Mapping → Automap**. Solid circles indicate required bones. Drag corresponding skeleton Transforms onto missing slots.

- Check left and right limbs and the spine chain. Use **Pose → Enforce T-Pose** after correcting assignments. A valid map alone cannot ensure correct twist.

![Skeleton Source bones · Avatar T-pose · Target Own Avatar](./assets/controls.svg)

- Under **Muscles & Settings**, move preview sliders through their ranges. Adjust individual limits if joints collapse. **Apply** and **Done** exit configuration.

- Configure the other model separately. Assign each model's own Avatar to its **Animator**, then assign the same Controller containing Humanoid clips.

- Retargeting transfers human muscle motion across mappings. Generic clips follow transform paths and cannot use this cross-skeleton mapping.
