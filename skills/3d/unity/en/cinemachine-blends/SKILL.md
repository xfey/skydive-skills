---
name: unity-cinemachine-blends
title: "Cinemachine Brain priority, blends and Timeline shots"
description: "Select the live camera by channel and priority or control shot duration explicitly on Timeline."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Cinemachine Brain", "Priority", "Custom Blends", "Timeline"]
sources:
  - title: "Cinemachine 3.1 · Cinemachine Brain"
    url: "https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineBrain.html"
  - title: "Cinemachine 3.1 · Cinemachine Blender Settings"
    url: "https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineBlending.html"
  - title: "Cinemachine 3.1 · Set up Timeline with Cinemachine Cameras"
    url: "https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/setup-timeline.html"
---

# Cinemachine Brain priority, blends and Timeline shots

**Main Camera → Inspector → Cinemachine Brain**

Select the live camera by channel and priority or control shot duration explicitly on Timeline.

- On the output Unity Camera inspect the Brain's **Channel Mask**. Only compatible Cinemachine Camera output channels participate.

- Set **Priority** on enabled Cinemachine Cameras. The highest eligible priority wins. At equal priority the most recently activated candidate takes precedence.

- Set **Default Blend** on the Brain. **Cut** switches immediately. **Ease In Out** uses a timed interpolation of camera state including lens values.

![Cut Instant · Ease In Out Brain duration · Timeline Shot overlap](./assets/controls.svg)

- Create a **Custom Blends** asset for From/To pairs. Entries match camera names. A reverse switch needs its own entry if its timing differs.

- In **Window → Sequencing → Timeline** add a **Cinemachine Track**, bind the Brain and drag Cinemachine Cameras onto the track to form shots.

- An active shot overrides normal priority selection. Butt clips for a cut or overlap them to set blend duration directly. Priority resumes outside shot control.
