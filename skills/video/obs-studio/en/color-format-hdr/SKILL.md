---
name: obs-studio-color-format-hdr
title: "SDR and HDR color formats and ranges"
description: "Coordinate bit depth, transfer function, signal range and encoder support across the output pipeline."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Color Format", "Color Space", "Color Range", "P010", "HDR"]
sources:
  - title: "Video Capture Devices with HDR support"
    url: "https://obsproject.com/kb/video-capture-devices-with-hdr-support"
  - title: "Audio/Video Formats Guide"
    url: "https://obsproject.com/kb/audio-video-formats-guide"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
---

# SDR and HDR color formats and ranges

Open `Settings > Advanced > Video`. Pixel format describes stored samples, color space tells the receiver how to interpret them and range sets nominal code values.

1. For common SDR delivery set `Color Format` to `NV12 (8-bit, 4:2:0, 2 planes)`, `Color Space` to `Rec. 709` and `Color Range` to `Limited`. This is a widely supported H.264 path.

2. For 8-bit luma, limited spans 16–235 and `Full` spans 0–255. Expanding full-range data as limited clips shadows and highlights. The reverse raises black and dulls white.

3. For HDR use `P010 (10-bit, 4:2:0, 2 planes)` with `Rec. 2100 (PQ)` or `Rec. 2100 (HLG)` to match the destination. Ten-bit limited luma uses 64–940. P010 by itself supplies precision without defining HDR.

![Limited-range SDR and HDR examples using NV12 and P010 respectively](./assets/diagram.svg)

4. Match capture-device color interpretation to the incoming feed. `SDR White Level` affects the reference white for SDR material in mixed compositions. `HDR Nominal Peak Level` sets nominal HDR peak luminance.

5. Select a compatible 10-bit encoder such as supported HEVC Main 10 and an HDR-capable destination. An 8-bit x264 output cannot carry this Rec. 2100 configuration.
