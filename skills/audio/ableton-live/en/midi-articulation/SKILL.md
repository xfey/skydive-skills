---
name: ableton-live-midi-articulation
title: "Arpeggiate, Connect and Ornament"
description: "Turn chords into stepped patterns, fill gaps and place grace notes relative to the grid."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Transform", "Arpeggiate", "Connect", "Ornament"]
sources:
  - title: "Ableton · Live 12 · MIDI Tools"
    url: "https://www.ableton.com/en/live-manual/12/midi-tools/"
---

# Arpeggiate, Connect and Ornament

Use Clip View’s `Transform` panel on a note selection. These tools write notes into the clip, so subsequent editing targets individual events.

1. Choose `Arpeggiate`. Set `Style` for order and `Steps` for transpositions. `Distance` uses scale degrees with a scale active and semitones otherwise.

2. Set `Rate` for spacing. `Gate` below **100%** shortens notes relative to the interval. Above **100%** it lengthens them.

3. `Connect` fills gaps. `Spread` bounds pitch variation, `Density` sets coverage, `Rate` sizes notes and `Tie` joins some neighbors.

![Where new attacks appear](./assets/diagram.svg)

4. In `Ornament` choose `Flam` or `Grace Notes`. Negative Flam `Position` places the attack before the note, positive takes time from it. **±100%** spans one grid unit.

5. Disable `Auto` to restore the initial selection and set parameters before applying with **⌘Enter** (**Ctrl+Enter**). Repeating Ornament adds more notes.
