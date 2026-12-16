---
name: ableton-live-parallel-rack
title: "Parallel Audio Effect Rack chains"
description: "Blend dry and processed branches and crossfade their outputs with the Chain Selector."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Audio Effect Rack", "Parallel Processing", "Chain Selector"]
sources:
  - title: "Ableton · Live 12 · Instrument, Drum and Effect Racks"
    url: "https://www.ableton.com/en/live-manual/12/instrument-drum-and-effect-racks/"
  - title: "Ableton · Live 12 · Live Keyboard Shortcuts"
    url: "https://www.ableton.com/en/live-manual/12/live-keyboard-shortcuts/"
---

# Parallel Audio Effect Rack chains

Devices within a chain run in series. An Audio Effect Rack sums the outputs of its active parallel chains.

1. Select audio effects in Device View and press **⌘G** (**Ctrl+G**). Show the Chain List and right-click its empty area to create a dry chain beside the processed chain.

2. Keep the empty chain dry. For a send-style effect set its `Dry/Wet` to **100%** on the other chain to avoid duplicating dry audio.

3. Keep both zones active at the same selector position. Adjust chain volumes for the blend. Two identical in-phase copies at unity sum to about **+6 dB**.

![One input, two paths, one sum](./assets/diagram.svg)

4. For a continuous blend open `Chain`. Span both zones across **0–127** and drag opposite upper fade handles across the overlap.

5. Map the Chain Selector to a Macro. Place shared processing after the rack to affect the sum. Audio racks have no Key or Vel zones.
