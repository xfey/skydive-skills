---
name: ableton-live-eq-eight
title: "EQ Eight stereo modes and band audition"
description: "Edit paired or independent curves, isolate a band and scale all gain-based filters."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["EQ Eight", "Mid/Side", "Audition"]
sources:
  - title: "Ableton · Live 12 · Live Audio Effect Reference"
    url: "https://www.ableton.com/en/live-manual/12/live-audio-effect-reference/#eq-eight"
---

# EQ Eight stereo modes and band audition

Load `Audio Effects > EQ Eight`. Double-click the spectrum to expand the display and expose the eight filters together.

1. In `Mode`, `Stereo` applies one curve to both channels. `L/R` separates left and right. `M/S` separates center and difference signals.

2. Use `Edit` to switch the active curve. Drag horizontally for `Freq` and vertically for `Gain`. **⌥-drag** (**Alt+drag**) changes `Q`.

3. Low cut, notch and high cut use vertical drag for Q. Box-select multiple nodes for joint edits.

![Frequency left to right](./assets/diagram.svg)

4. Enable headphone `Audition` and hold a node to isolate its band. `Adaptive Q` narrows the response as boost or cut increases.

5. `Scale` changes the gain of all gain-capable bands, leaving cuts and notches with no gain control unaffected. Match output level with global `Gain`.
