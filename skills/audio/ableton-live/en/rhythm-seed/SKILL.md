---
name: ableton-live-rhythm-seed
title: "Rhythm and Seed MIDI generators"
description: "Build repeating step patterns or random notes constrained by register, density and polyphony."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Generate", "Rhythm", "Seed"]
sources:
  - title: "Ableton · Live 12 · MIDI Tools"
    url: "https://www.ableton.com/en/live-manual/12/midi-tools/"
---

# Rhythm and Seed MIDI generators

Clip View’s `Generate` panel writes into a time selection or the loop. Incoming notes can replace existing notes where they overlap.

1. Choose `Rhythm`. Set `Steps` up to **16** and `Step Duration`. Eight sixteenth-note steps repeat twice in one bar of 4/4.

2. `Density` counts hits per pattern. `Pattern` selects an arrangement of those hits. `Shift` offsets it in whole steps.

3. `Split` adds a probability of dividing a step in two. `Freq` sets the accent interval in notes. At **1** every hit is accented.

![Grid and generation limits](./assets/diagram.svg)

4. Switch to `Seed` for random pitches, lengths and velocities within ranges. `Voices` caps simultaneous notes. `Density` works against the current grid.

5. Turn off `Auto` to adjust without writing and press **⌘Enter** (**Ctrl+Enter**) to generate. Undo affects the notes while retaining the tool settings.
