---
name: obs-studio-stinger-transition-point
title: "Stinger transition point and audio fade"
description: "Place a scene cut behind an opaque video frame and choose when the outgoing audio fades."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Stinger", "Transition Point", "Audio Fade Style"]
sources:
  - title: "Track Matte Stinger Transitions"
    url: "https://obsproject.com/kb/track-matte-stinger-transitions"
  - title: "OBS Studio · obs-transitions · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-transitions/data/locale/en-US.ini"
---

# Stinger transition point and audio fade

A conventional Stinger plays a video above both scenes and switches the underlying picture once. The clip supplies the total duration.

1. In `Scene Transitions` click +, choose `Stinger` and select `Video File`. Use a clip with alpha where the scenes should remain visible. Leave `Use a Track Matte` off for a single cut.

2. Find the interval in which the overlay covers the entire canvas. For coverage from 400 to 600 ms, place `Transition Point` around 500 ms.

3. Set `Transition Point Type` to `Time` for milliseconds or `Frame` for frames. Convert elapsed frames with **ms = 1000 × frames / clip fps**. At 30 fps, 15 frames take 500 ms.

![A cut at 500 ms hidden by full coverage from 400 to 600 ms above an audio crossfade](./assets/diagram.svg)

4. For `Audio Fade Style` choose `Fade out to transition point then fade in` to separate the scene sounds at the cut, or `Crossfade` to overlap them. The transition clip’s own audio is a separate signal.

5. Where available, `Preload Video to RAM` trades memory for reduced startup reads. If different parts must switch at different times, use `Use a Track Matte`.
