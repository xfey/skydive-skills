---
name: ableton-live-delay
title: "Delay time changes and stereo feedback"
description: "Set synced repeats, alternate channels and choose how delay-time movements affect pitch."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Delay", "Feedback", "Ping Pong"]
sources:
  - title: "Ableton · Live 12 · Live Audio Effect Reference"
    url: "https://www.ableton.com/en/live-manual/12/live-audio-effect-reference/#delay"
---

# Delay time changes and stereo feedback

In `Audio Effects > Delay`, each side has its own delay time. Stereo Link applies the left-hand settings to both sides.

1. Choose `Sync` to count sixteenths. **3** gives a dotted eighth and **4** a quarter note. Choose `Time` for milliseconds.

2. `Feedback` returns output to the input for repeated echoes. `Ping Pong` alternates the delayed signal between channels.

3. Move the filter display horizontally for frequency and vertically for bandwidth. Set LFO rate and modulation depth for moving echoes.

![Repeat timing and transitions](./assets/diagram.svg)

4. When automating time, `Repitch` bends pitch, `Fade` crossfades between times and `Jump` switches immediately with possible clicks.

5. Use `Dry/Wet` for insert balance. On a dedicated return set it to **100%** so the send controls only the echo level.
