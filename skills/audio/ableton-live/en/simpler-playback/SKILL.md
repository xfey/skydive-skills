---
name: ableton-live-simpler-playback
title: "Simpler Classic, 1-Shot and Slice playback"
description: "Choose sustain, release and slice behavior and switch between automatic and manual markers."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Simpler", "Classic", "One-Shot", "Slice"]
sources:
  - title: "Ableton · Live 12 · Live Instrument Reference"
    url: "https://www.ableton.com/en/live-manual/12/live-instrument-reference/#simpler"
---

# Simpler Classic, 1-Shot and Slice playback

Drop a sample into Simpler and select a playback mode beside the waveform. Mode determines how note length affects playback.

1. `Classic` supports polyphonic pitched playback, an ADSR envelope and a sustain loop. Adjust loop boundaries to define the repeating region.

2. `1-Shot` is monophonic with no loop. `Trigger` continues after release. `Gate` fades on release according to `Fade Out`.

3. In `Slice`, select `Transient` and raise `Sensitivity` for more slices, up to **64**. **⌥-click** (**Alt+click**) a marker to switch automatic and manual status.

![Playback after note-on](./assets/diagram.svg)

4. `Beat` follows `Division`, `Region` creates equal spans and `Manual` uses double-clicked boundaries. Drag markers to move them.

5. Under `Playback`, `Mono` replaces the last slice, `Poly` permits overlap and `Thru` continues from the slice start to the sample end.
