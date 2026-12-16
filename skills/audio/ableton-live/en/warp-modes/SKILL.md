---
name: ableton-live-warp-modes
title: "Warp algorithms and Beats transient loops"
description: "Choose among six stretching modes and control grain tails, pitch coupling and formant preservation."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Beats", "Tones", "Texture", "Re-Pitch", "Complex Pro"]
sources:
  - title: "Ableton · Live 12 · Audio Clips, Tempo, and Warping"
    url: "https://www.ableton.com/en/live-manual/12/audio-clips-tempo-and-warping/#warp-modes"
---

# Warp algorithms and Beats transient loops

With `Warp` enabled in Clip View, choose a mode by what should survive a tempo change.

1. **Beats** preserves attacks. Set `Preserve` to `Transients` or a beat division. Lower `Transient Envelope` from **100** toward **0** for shorter, gated tails.

2. In `Transient Loop Mode`, Off leaves silence after a segment. Forward returns to a midpoint zero crossing. Back-and-Forth reverses there and plays forward again.

3. **Tones** adapts `Grain Size` to pitched monophonic material. **Texture** uses fixed grain size for diffuse layers and adds randomness with `Fluctuation`.

![Beats between two transients](./assets/diagram.svg)

4. **Re-Pitch** links speed to pitch. Twice the speed raises pitch one octave and disables independent transposition.

5. **Complex** handles mixed material. In **Complex Pro**, `Formants` at **100%** preserves resonances when transposing. Start `Envelope` at **128**, lower for higher registers and raise for lower ones.
