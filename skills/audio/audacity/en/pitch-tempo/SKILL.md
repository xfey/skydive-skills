---
name: audacity-pitch-tempo
title: "Pitch, tempo, speed and progressive stretching"
description: "Choose independent or coupled pitch and duration changes, a continuous ramp or extreme time expansion."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Change Pitch", "Change Tempo", "Change Speed and Pitch", "Sliding Stretch", "Paulstretch"]
sources:
  - title: "Audacity Manual · Change Pitch"
    url: "https://manual.audacityteam.org/man/change_pitch.html"
  - title: "Audacity Manual · Change Speed and Pitch"
    url: "https://manual.audacityteam.org/man/change_speed.html"
  - title: "Audacity Manual · Change Tempo"
    url: "https://manual.audacityteam.org/man/change_tempo.html"
  - title: "Audacity Manual · Sliding Stretch"
    url: "https://manual.audacityteam.org/man/sliding_stretch.html"
  - title: "Audacity Manual · Paulstretch"
    url: "https://manual.audacityteam.org/man/paulstretch.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Pitch, tempo, speed and progressive stretching

The processors under `Effect > Pitch and Tempo` render a selection. Use `Edit > Audio Clips > Pitch and Speed` for editable clip settings.

1. `Change Pitch` keeps duration. A shift of n semitones multiplies frequency by 2^(n/12). A rise of 12 semitones doubles it.

2. `Change Tempo` preserves pitch. Set `Percent Change` to 100 × (new BPM ÷ old BPM − 1). Going from 100 to 125 BPM shortens 10 s to 8 s.

3. `Change Speed and Pitch` couples both. A `Speed Multiplier` of 2 halves duration and raises pitch one octave.

![Change Pitch +12 · 10 s · Change Tempo +25% · 8 s · Change Speed and Pitch ×2 · 5 s](./assets/diagram.svg)

4. `Sliding Stretch` interpolates between `Initial Tempo Change (%)` and `Final Tempo Change (%)`. Set the initial and final pitch shifts separately for a glide.

5. `Paulstretch` uses `Stretch Factor` for extreme expansion. Smaller `Time Resolution (seconds)` retains more rhythmic detail. Larger windows smear attacks into sustained textures.
