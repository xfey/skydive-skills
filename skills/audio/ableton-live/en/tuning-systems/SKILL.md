---
name: ableton-live-tuning-systems
title: "Scala tuning systems and track bypass"
description: "Load microtonal pitch layouts, retune existing MIDI material and calibrate reference frequency."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Tunings", "Scala", "MPE"]
sources:
  - title: "Ableton · Live 12 · Using Tuning Systems"
    url: "https://www.ableton.com/en/live-manual/12/using-tuning-systems/"
---

# Scala tuning systems and track bypass

A tuning system changes the Set’s pitch map. Clip scale selectors disappear while it is loaded.

1. Double-click a file under `Tunings` in the browser or drag an `.scl` or `.ascl` into the tuning section. Live stores it in the Set.

2. By default notes stay on their rows while frequencies change. Hover over the piano roll to read pitch and frequency in the status bar.

3. Before loading, enable `Options > Retune Set On Loading Tuning Systems` to approximate previous pitches. Overlapping notes mapped to the same row may merge or shorten.

![Note positions versus frequencies](./assets/diagram.svg)

4. Choose `Octave` and `Note` to identify a reference. Change `Ref. Pitch/Freq` to shift the tuning audibly.

5. Use `Bypass Tuning` for individual MIDI tracks. Compatible MPE plug-ins need a pitch bend range of **48 semitones**.
