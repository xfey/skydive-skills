---
name: obs-studio-expander-detection
title: "Expander ratio and detection"
description: "Reduce quiet signals proportionally and select RMS or peak detection for the opening response."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Expander", "Detection", "RMS"]
sources:
  - title: "Expander Filter"
    url: "https://obsproject.com/kb/expander-filter"
  - title: "OBS Studio · obs-filters · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/en-US.ini"
---

# Expander ratio and detection

Downward expansion increases the distance between quiet material and the threshold. Loud passages pass through at unity before output gain.

1. Open a source menu in `Audio Mixer`, choose `Filters` and add `Expander`. Under `Presets` choose `Expander` for gradual attenuation or `Gate` for a steeper starting ratio.

2. Place `Threshold` above the residual noise and below quiet speech. At `Ratio` **2∶1**, a steady input 10 dB below threshold ends up 20 dB below it.

3. With −40 dB threshold, −50 dB becomes approximately −60 dB after settling. Keep `Output Gain` at 0 dB for this calculation.

![Below a −40 dB threshold a 2∶1 expander maps −50 dB to −60 dB](./assets/diagram.svg)

4. For `Detection` choose `RMS` for a short averaged level or `Peak` for immediate sensitivity to transients. Peaks can open the expander on isolated clicks.

5. Try `Attack` of 5–10 ms to restore speech and `Release` of 50–150 ms for attenuation between phrases. Longer releases preserve more ambience.
