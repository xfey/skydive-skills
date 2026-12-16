---
name: audacity-level-targets
title: "LUFS, RMS, peak normalization and Amplify"
description: "Choose a loudness, average energy, peak ceiling or common gain change for selected audio."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Loudness Normalization", "Normalize", "Amplify", "RMS", "LUFS"]
sources:
  - title: "Audacity Manual · Loudness Normalization"
    url: "https://manual.audacityteam.org/man/loudness_normalization.html"
  - title: "Audacity Manual · Normalize"
    url: "https://manual.audacityteam.org/man/normalize.html"
  - title: "Audacity Manual · Amplify"
    url: "https://manual.audacityteam.org/man/amplify.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# LUFS, RMS, peak normalization and Amplify

All three processors under `Effect > Volume and Compression` apply gain. The measurement used to calculate that gain determines what matches.

1. In `Loudness Normalization` select `perceived loudness` for a LUFS target or `RMS` for unweighted average level. Use the complete program for integrated loudness.

2. `Treat mono as dual-mono (recommended)` accounts for mono playback over two channels. Turning it off changes the mono LUFS calculation by about 3 dB.

3. `Normalize` sets each selected track’s peak using `Normalize peak amplitude to`. Use `Remove DC offset (center on 0.0 vertically)` alone to recenter a displaced waveform.

![Loudness Normalization LUFS / RMS · Normalize Match track peaks · Amplify Same +4 dB](./assets/diagram.svg)

4. Leave `Normalize stereo channels independently` off to preserve the left/right balance. Enable it only when matching the channels separately is intentional.

5. `Amplify` applies the same dB change across tracks. `Amplification (dB)` and `New Peak Amplitude (dB)` are linked. A −7 dB peak plus 4 dB reaches −3 dB.
