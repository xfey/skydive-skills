---
name: obs-studio-mixer-mono-sync
title: "Mixer gain, mono, balance and sync offset"
description: "Center a one-sided microphone and calculate millisecond offsets from recorded sync events."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Audio Mixer", "Mono", "Balance", "Sync Offset"]
sources:
  - title: "Audio Mixer Guide"
    url: "https://obsproject.com/kb/audio-mixer-guide"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
---

# Mixer gain, mono, balance and sync offset

`Edit > Advanced Audio Properties` exposes one row per source. Clear `Active Sources Only` to include inactive inputs while editing a collection.

1. Watch the left and right meters in `Audio Mixer`. Set `Volume` numerically or use the fader. **0 dB** on the fader means unity gain, while a meter reaching **0 dBFS** has no digital headroom.

2. For a microphone on one side of a stereo pair, enable `Mono`. Downmixing combines channels and feeds both sides. Opposite-polarity copies can cancel.

3. With stereo retained, `Balance` attenuates one side. It cannot reconstruct a missing channel. Recheck peaks after changing the downmix.

![Moving an early audio impulse 100 ms later aligns it with the video](./assets/diagram.svg)

4. Compare a visible impact with its waveform in a recording. If audio precedes the picture by n frames, enter **+1000n/fps** ms in `Sync Offset`. Three frames at 30 fps equal +100 ms.

5. If audio arrives late, delay the earlier video with `Render Delay`. A constant offset corrects a fixed lead. Drift that grows over time points to clock or timestamp differences.
