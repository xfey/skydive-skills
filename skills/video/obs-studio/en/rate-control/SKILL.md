---
name: obs-studio-rate-control
title: "CBR, VBR, CQP and CRF rate control"
description: "Choose a bitrate target or a quality target and estimate recording size from measured throughput."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["CBR", "VBR", "CQP", "CRF"]
sources:
  - title: "Advanced Recording Settings Guide"
    url: "https://obsproject.com/kb/advanced-recording-settings-guide"
  - title: "Recording Encoder Presets Guide"
    url: "https://obsproject.com/kb/recording-encoder-presets-guide"
  - title: "OBS Studio · obs-nvenc · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-nvenc/data/locale/en-US.ini"
  - title: "OBS Studio · obs-x264 · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-x264/data/locale/en-US.ini"
---

# CBR, VBR, CQP and CRF rate control

In `Settings > Output` choose `Advanced`. Select an encoder in `Streaming` or standard `Recording`. The available modes and their names depend on that encoder.

1. For constrained live upload use CBR when required by the service. On current NVENC choose `Rate Control > Constant Bitrate` and set `Bitrate`. Reserve upload capacity for audio and transport overhead.

2. VBR lets difficult frames use more bits. On NVENC `Variable Bitrate` pairs an average target with `Maximum Bitrate (0 = Level Limit)`. A high peak can still exceed a narrow uplink.

3. For local capture use CQP (`Constant QP` on NVENC) for a quantizer target or x264 `Rate Control` with `CRF` for perceptual quality targeting. File size varies with motion and noise.

![Illustrative bitrate variation over time under three control strategies](./assets/diagram.svg)

4. Try **16–23** for H.264 CQP or CRF. Lower numbers usually mean higher quality and larger files. Equal numbers across encoders need not match visually.

5. Estimate decimal GB as **total average Mb/s × seconds / 8000**. A combined 20 Mb/s for an hour is about 9 GB before container overhead.
