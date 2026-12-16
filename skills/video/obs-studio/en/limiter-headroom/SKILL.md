---
name: obs-studio-limiter-headroom
title: "Limiter ceiling and mix headroom"
description: "Catch source peaks after processing and account for gain added by faders and summation."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Limiter", "Threshold", "True Peak (Higher CPU usage)"]
sources:
  - title: "Limiter Filter"
    url: "https://obsproject.com/kb/limiter-filter"
  - title: "Audio Mixer Guide"
    url: "https://obsproject.com/kb/audio-mixer-guide"
  - title: "OBS Studio · obs-filters · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/en-US.ini"
---

# Limiter ceiling and mix headroom

A source limiter constrains peaks at its position in the signal chain. Downstream gain and other sources can still raise the final mix.

1. In `Audio Mixer` open the source menu and choose `Filters`. Add `Limiter` below EQ, compression and gain so those stages feed the limiter.

2. Set `Threshold` to the desired source ceiling, for example −3 dB. A lower ceiling catches more peaks and leaves more space for other sources.

3. `Release` sets the recovery after a peak. Start around 60 ms. Longer recovery smooths the gain change but can suppress following words.

![Peak limiting on one source and summation of two correlated signals](./assets/diagram.svg)

4. Two identical, in-phase peaks at −6 dB each can sum near 0 dB. A positive mixer gain can also undo the headroom created by the filter.

5. In `Settings > Audio` set `Peak Meter Type` to `True Peak (Higher CPU usage)` for intersample peak estimates. This changes metering only. It cannot repair clipping in the capture device.
