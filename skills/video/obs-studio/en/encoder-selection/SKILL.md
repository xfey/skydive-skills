---
name: obs-studio-encoder-selection
title: "Hardware encoders and x264 workload"
description: "Match a platform encoder to the required codec and adjust preset cost independently of rendering."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["VideoToolbox", "NVENC", "QSV", "AMF", "x264"]
sources:
  - title: "Recording Encoder Presets Guide"
    url: "https://obsproject.com/kb/recording-encoder-presets-guide"
  - title: "Advanced NVENC Options (31.0)"
    url: "https://obsproject.com/kb/advanced-nvenc-options"
  - title: "OBS Studio · mac-videotoolbox · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/mac-videotoolbox/data/locale/en-US.ini"
---

# Hardware encoders and x264 workload

H.264, HEVC and AV1 describe bitstreams. VideoToolbox, NVENC, Quick Sync and AMF expose platform hardware. Available combinations depend on silicon, drivers and output support.

1. Open `Settings > Output` and set `Output Mode` to `Advanced`. Inspect `Video Encoder` in `Streaming` or in standard `Recording`. Choose a codec accepted by the service or editor first.

2. On macOS look for `Apple VT H264 Hardware Encoder` or `Apple VT HEVC Hardware Encoder` on supported hardware. `Apple VT H264 Software Encoder` uses software despite the shared Apple VT prefix.

3. Windows commonly offers NVIDIA NVENC, Intel QSV or AMD AMF. Linux builds may expose NVENC, QSV or VA-API depending on the driver and package.

![Four hardware encoding options alongside CPU-based x264](./assets/diagram.svg)

4. x264 runs H.264 on the CPU. Choose a faster `CPU Usage Preset (higher = less CPU)` to reduce load. On NVENC move `Preset` toward P1 for speed or P7 for more work per frame.

5. Hardware encoding frees CPU time but scene composition still needs GPU time. In `Docks > Stats` compare `Frames missed due to rendering lag` with `Skipped frames due to encoding lag` before changing the encoder.
