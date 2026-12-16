---
name: obs-studio-capture-device-timing
title: "Capture device buffering and input range"
description: "Negotiate a camera mode, trade latency against jitter and interpret incoming video levels."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Video Capture Device", "Buffering", "Color Range"]
sources:
  - title: "Video Capture Sources"
    url: "https://obsproject.com/kb/video-capture-sources"
  - title: "OBS Studio · mac-avcapture · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/mac-avcapture/data/locale/en-US.ini"
  - title: "OBS Studio · win-dshow · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/win-dshow/data/locale/en-US.ini"
---

# Capture device buffering and input range

Device properties describe incoming frames. Output color settings apply later to the whole composition.

1. Use + in `Sources` and add `Video Capture Device`. On macOS select `Device`. Clear `Use Preset` where available to choose `Resolution`, `Frame rate` and `Input format` directly.

2. On Windows set `Resolution/FPS Type` to `Custom`. Choose a supported combination of `Resolution`, frame rate and `Video Format`. A compressed mode may allow higher rates over USB.

3. Start with `Buffering` set to `Auto-Detect`. `Enable` smooths irregular delivery and adds latency. Try `Disable` for lower delay. macOS devices may offer `Use Buffering`.

![Nominal 8-bit luma endpoints of 16–235 and 0–255](./assets/diagram.svg)

4. Match `Color Range` to the input. For 8-bit luma `Limited` maps 16–235 to black–white and `Full` uses 0–255. Decoding limited as full lifts blacks.

5. On Windows `Deactivate when not showing` releases an idle device. Leave it off for rapid cuts if the camera takes time to reacquire signal. Linux V4L2 controls vary by driver.
