---
name: obs-studio-noise-gate
title: "Noise Gate thresholds and timing"
description: "Set separate opening and closing levels and preserve syllables with attack, hold and release."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Noise Gate", "Open Threshold", "Close Threshold"]
sources:
  - title: "Noise Gate Filter"
    url: "https://obsproject.com/kb/noise-gate-filter"
  - title: "OBS Studio · obs-filters · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/en-US.ini"
---

# Noise Gate thresholds and timing

A gate opens when the input rises above one threshold and closes below a lower threshold. This gap prevents rapid switching around one level.

1. Use the microphone menu in `Audio Mixer` to open `Filters`. Add `Noise Gate` after suppression. Compare the room floor with the quietest speech on the meter.

2. For a −50 dB floor and −30 dB soft speech try `Close Threshold` at −42 dB and `Open Threshold` at −35 dB. Between them the previous state matters.

3. `Attack Time` controls the opening ramp. Start around 10 ms and shorten if consonants vanish after crossing the opening level.

![The input crosses separate opening and closing thresholds above the gate envelope](./assets/diagram.svg)

4. `Hold Time` keeps the gate open after falling below the closing level. Try 150–250 ms to bridge short gaps between syllables.

5. `Release Time` fades down after the hold. Lengthen it for abrupt endings. If noise remains during speech, adjust suppression upstream.
