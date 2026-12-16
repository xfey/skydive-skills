---
name: ableton-live-mpe-expression
title: "Per-note pitch bend, Slide and Pressure"
description: "Edit MPE curves on individual notes and separate continuous expression from attack and release velocity."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["MPE", "Pitch Bend", "Slide", "Pressure"]
sources:
  - title: "Ableton · Live 12 · Editing MPE"
    url: "https://www.ableton.com/en/live-manual/12/editing-mpe/"
  - title: "Ableton · Live 12 · MIDI Tools"
    url: "https://www.ableton.com/en/live-manual/12/midi-tools/"
---

# Per-note pitch bend, Slide and Pressure

MIDI Polyphonic Expression gives simultaneous notes independent curves. An MPE-capable instrument determines how each dimension sounds.

1. For recording, enable `MPE` on the controller input under `Settings > Link, Tempo & MIDI`. Its track input uses `All Channels`.

2. Open a MIDI clip’s `Note Expression` tab. Select a note to expose its envelopes and dim neighboring notes. Hand-drawn notes also accept MPE.

3. Edit pitch bend on the note, or expose the `Pitch Bend` lane for a separate curve. Click a segment to add a breakpoint and click a point to remove it.

![One note across its duration](./assets/diagram.svg)

4. Drag points in `Slide` for the Y-axis and `Pressure` for polyphonic aftertouch. `Velocity` and `Release Velocity` use individual markers.

5. For periodic motion use `Transform > LFO`, select the expression destination and adjust `Rate` and `Amount`. Inspect the resulting curve in the expression editor.
