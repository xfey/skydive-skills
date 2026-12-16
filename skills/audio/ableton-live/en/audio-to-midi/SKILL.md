---
name: ableton-live-audio-to-midi
title: "Harmony, melody and drum conversion"
description: "Choose a detection model, refine note onsets and distinguish transcription from slicing."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Audio to MIDI", "Harmony", "Melody", "Drums"]
sources:
  - title: "Ableton · Live 12 · Converting Audio to MIDI"
    url: "https://www.ableton.com/en/live-manual/12/converting-audio-to-midi/"
---

# Harmony, melody and drum conversion

Right-click an audio clip to create a MIDI track with detected notes and an instrument. Choose the command by the source’s pitch structure.

1. `Convert Harmony to New MIDI Track` resolves several pitches at once. Inspect stacked notes for extra harmonics.

2. `Convert Melody to New MIDI Track` follows one pitch line. Use a source with clearly separated attacks.

3. `Convert Drums to New MIDI Track` distinguishes kick, snare and hi-hat events and loads a Drum Rack.

![How audio becomes notes](./assets/diagram.svg)

4. For melody or drums, add, move or delete transient markers before converting to adjust detected note starts.

5. Use `Slice to New MIDI Track` to trigger the original audio instead. Choose transients, Warp Markers or beat divisions and keep the count within **128** chains.
