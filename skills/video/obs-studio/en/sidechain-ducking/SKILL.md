---
name: obs-studio-sidechain-ducking
title: "Sidechain ducking with a microphone"
description: "Use a microphone as the compressor detector to lower a separate background source only during speech."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Compressor", "Sidechain/Ducking Source", "Ducking"]
sources:
  - title: "Compressor Filter"
    url: "https://obsproject.com/kb/compressor-filter"
  - title: "OBS Studio · obs-filters · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/en-US.ini"
---

# Sidechain ducking with a microphone

The compressor belongs on the sound that should become quieter. The selected sidechain supplies detector levels while keeping its own audio path.

1. Keep speech and background on separate rows in `Audio Mixer`. On the **background** row open `Filters` and add `Compressor`.

2. Set `Sidechain/Ducking Source` to the microphone. Selecting an already mixed desktop signal would also trigger ducking on unrelated sounds.

3. Try `Threshold` at −24 dB and `Ratio` at 4∶1. A sustained mic level of −12 dB exceeds the threshold by 12 dB and requests about **9 dB** reduction on the background.

![Mic detector drives 9 dB of background reduction with a 300 ms release](./assets/diagram.svg)

4. Start with `Attack` at 10 ms and `Release` at 300 ms. A short attack makes space for the first word. A slower release bridges pauses between words.

5. Leave `Output Gain` at 0 dB for unchanged idle level. Raise the threshold if room sound triggers reduction, or lower it if quiet speech fails to trigger.
