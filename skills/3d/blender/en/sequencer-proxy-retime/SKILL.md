---
name: blender-sequencer-proxy-retime
title: "Edit with proxies and retime a silent insert"
description: "Generate smaller previews and stretch a video insert to twice its duration with a Speed Control strip."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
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

# Edit with proxies and retime a silent insert

For a silent 120-frame insert at the scene frame rate, half speed needs 240 timeline frames. Leave that space before the next cut.

1. In the Video Sequencer switch to **Sequencer & Preview**. In the preview **N → View** sidebar set **Proxy Render Size 25%** for 4K sources and let proxies build.
2. Select only the video strip. Use **F3 → Speed Control** in the timeline to create the effect above it.
3. Select the effect, open the **N** sidebar’s effect settings and choose **Multiply**. Enter **0.5**. With the original span only the first 60 source frames play.

![Source coverage · 120 frames · 1× · 120 frames · 0.5×](./assets/setup-speed.svg)

4. Extend the right handle of the **source** strip by **120 frames**. The effect follows the input range. The second half of the source now fits.
5. Compare **Interpolation** on and off at the middle of a fast movement. It blends adjacent frames and can leave double edges. Audio needs separate timing.
6. Return the preview to full resolution to assess edges. If the final frame freezes early, compare the input span with **source duration ÷ speed** and trim excess still frames.

![Timeline length · Input · 120 · Half speed · 240](./assets/result-retime.svg)
