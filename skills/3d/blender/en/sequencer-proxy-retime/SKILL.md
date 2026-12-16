---
name: blender-sequencer-proxy-retime
title: "Video Sequencer proxies, Speed Control and strip duration"
description: "Set preview resolution and calculate source coverage for a speed multiplier."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Video Sequencer", "proxy", "Speed Control", "slow motion", "VSE"]
sources:
  - title: "Blender 4.5 · Proxy"
    url: "https://docs.blender.org/manual/en/4.5/editors/video_sequencer/sequencer/sidebar/proxy.html"
  - title: "Blender 4.5 · Speed Control Strip"
    url: "https://docs.blender.org/manual/en/4.5/video_editing/edit/montage/strips/effects/speed_control.html"
---

# Video Sequencer proxies, Speed Control and strip duration

At matching frame rates, timeline duration = source duration ÷ speed. At 0.5×, 120 source frames occupy 240 timeline frames.

- In the Video Sequencer switch to **Sequencer & Preview**. In the preview **N → View** sidebar set **Proxy Render Size 25%** for 4K sources and let proxies build.

- Select only the video strip. Use **F3 → Speed Control** in the timeline to create the effect above it.

- Select the effect, open the **N** sidebar’s effect settings and choose **Multiply**. Enter **0.5**. With the original span only the first 60 source frames play.

![Source coverage · 120 frames · 1× · 120 frames · 0.5×](./assets/setup-speed.svg)

- Extend the right handle of the **source** strip by **120 frames**. The effect follows the input range. The second half of the source now fits.

- Compare **Interpolation** on and off at the middle of a fast movement. It blends adjacent frames and can leave double edges. Audio needs separate timing.

- Return the preview to full resolution to assess edges. If the final frame freezes early, compare the input span with **source duration ÷ speed** and trim excess still frames.

![Timeline length · Input · 120 · Half speed · 240](./assets/result-retime.svg)
