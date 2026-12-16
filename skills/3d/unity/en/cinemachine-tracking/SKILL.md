---
name: unity-cinemachine-tracking
title: "Cinemachine 3 tracking, composition and noise"
description: "Map older virtual camera controls to Cinemachine 3 position, rotation and noise components."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Cinemachine Camera", "Body", "Aim", "Noise", "Tracking Target"]
sources:
  - title: "Cinemachine 3.1 · Cinemachine Camera"
    url: "https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineCamera.html"
  - title: "Cinemachine 3.1 · Add procedural behavior to a Cinemachine Camera"
    url: "https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/setup-procedural-behavior.html"
  - title: "Cinemachine 3.1 · Apply noise to simulate camera shake"
    url: "https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/setup-apply-noise.html"
---

# Cinemachine 3 tracking, composition and noise

**GameObject → Cinemachine → Cinemachine Camera**

Map older virtual camera controls to Cinemachine 3 position, rotation and noise components.

- With Cinemachine 3.1, select the new camera. A Cinemachine Brain on the output Unity Camera applies its shot.

- The old **Virtual Camera** corresponds to **Cinemachine Camera**. Assign **Tracking Target** and enable a separate **Look At Target** to aim elsewhere.

- For the former **Body**, set **Position Control → Follow**. **Binding Mode** defines the offset axes and **Follow Offset** sets the desired displacement.

![Follow Position · Composer Screen framing · Perlin Noise gain](./assets/controls.svg)

- For **Aim**, choose **Rotation Control → Rotation Composer**. Set screen position in Game view. A dead zone allows movement before reframing.

- Increase damping for slower correction. Tune position and rotation separately before adding shake to distinguish tracking lag from noise.

- Select **Noise → Basic Multi Channel Perlin** and assign a **Noise Profile**. Amplitude Gain scales displacement and Frequency Gain scales playback rate.
