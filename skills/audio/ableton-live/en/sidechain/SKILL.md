---
name: ableton-live-sidechain
title: "Compressor and Glue Compressor sidechain ducking"
description: "Filter an external detector signal and set the depth and recovery of gain reduction on another track."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Compressor", "Glue Compressor", "Sidechain EQ"]
sources:
  - title: "Ableton · Live 12 · Live Audio Effect Reference"
    url: "https://www.ableton.com/en/live-manual/12/live-audio-effect-reference/"
  - title: "Ableton · Live 12 · Routing and I/O"
    url: "https://www.ableton.com/en/live-manual/12/routing-and-i-o/"
---

# Compressor and Glue Compressor sidechain ducking

Place the compressor on the track that should dip. The external input controls gain reduction without being added to the audible output.

1. Expand the title-bar triangle. Enable `Sidechain` (or `External` and `Source`) and choose the track and tap. Use `Post FX` to ignore its fader or `Post Mixer` to follow it.

2. Set the detector’s `Dry/Wet` or `Mix` to **100%** for external-only triggering. `Gain` or `SC Gain` sets detector level.

3. Enable the sidechain EQ (`SC Filter` on the External panel). Audition with headphones to isolate the trigger band, then disengage audition.

![Detector signal versus audible gain](./assets/diagram.svg)

4. Lower `Threshold` until reduction registers. Raise `Ratio` for greater attenuation. `Attack` sets onset and `Release` sets recovery between hits.

5. Glue’s `Range` caps reduction. At **0 dB** it prevents compression. The main `Dry/Wet` blends processed audio with the original, independently of the detector.
