---
name: audition-stretch-pitch
title: "Stretch and Pitch processing and clip stretching"
description: "Set exact duration independently of pitch or link both for a tape-speed change."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Stretch and Pitch", "iZotope Radius", "Realtime", "Varispeed"]
sources:
  - title: "Time and pitch manipulation effects | Audition"
    url: "https://helpx.adobe.com/audition/desktop/effects-reference/time-pitch-manipulation-effects.html"
  - title: "Stretching clips in a multitrack session using Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/mixing-multitrack-sessions/multitrack-clip-stretching.html"
---

# Stretch and Pitch processing and clip stretching

Stretch percentage equals new duration divided by original duration times 100. At 125%, eight seconds become ten.

1. In Waveform open `Effects > Time and Pitch > Stretch and Pitch (process)`. Choose **iZotope Radius**, unlock stretch and pitch, enter **New Duration** and leave **Pitch Shift** at zero.

2. Set a semitone offset to transpose. Choose the **Audition** algorithm for a changing rate with different initial and final values. **Apply** changes the waveform.

![Source · 8 s · 100% · Independent pitch · 10 s · 125% · Varispeed · Longer → lower pitch](./assets/diagram.svg)

3. In Multitrack choose `Clip > Stretch > Enable Global Clip Stretching`. Drag either upper white triangle. Select several clips to stretch them proportionally.

4. Under **Properties > Stretch**, choose **Realtime** to hear edits as you drag or **Rendered (High Quality)** for playback from processed audio. **Off** restores original length.

5. Choose **Monophonic** for a single voice, **Polyphonic** for a mix or **Varispeed** to couple speed and pitch. In Polyphonic mode raise **Transient Sensitivity** to anchor attacks.
