---
name: audition-limiter
title: "Hard Limiter timing and true peak ceilings"
description: "Drive peaks into a ceiling, set recovery time and control intersample overshoots."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Hard Limiter", "Look-Ahead", "True Peak"]
sources:
  - title: "Apply amplitude and compression effects to audio | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/amplitude-compression-effects.html"
  - title: "Adjusting loudness to match across the file | Audition"
    url: "https://helpx.adobe.com/audition/desktop/editing-audio-files/match-loudness.html"
  - title: "How to use special effects with Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/special-effects.html"
---

# Hard Limiter timing and true peak ceilings

Sample peaks measure individual values. Reconstructing the waveform between them can reveal a higher true peak.

1. Insert `Effects > Amplitude and Compression > Hard Limiter` after gain-changing effects. **Maximum Amplitude** sets the ceiling. Begin with **Input Boost** at 0 dB.

2. Raise **Input Boost** to drive more peaks into limiting. A −3 dBFS peak boosted 4 dB needs about 2 dB of reduction at a −1 dBFS ceiling.

![Input Boost · Raise the signal · Maximum Amplitude · Constrain peaks · True Peak · Between samples](./assets/diagram.svg)

3. Set **Look-Ahead Time** to at least 5 ms to anticipate peaks. Start **Release Time** near 100 ms. A long release holds down audio after each peak.

4. Enable **Link Channels** so the same gain reduction preserves stereo position. Compare bypass at similar listening levels.

5. For a dBTP specification use **True Peak** where offered, or set **Maximum True Peak Level** in `Window > Match Loudness`. Measure again after lossy encoding.
