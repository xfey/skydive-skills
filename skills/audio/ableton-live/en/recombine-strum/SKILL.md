---
name: ableton-live-recombine-strum
title: "Recombine properties and Strum timing"
description: "Permute one note property or stagger chord attacks by pitch with a controllable curve."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Transform", "Recombine", "Strum"]
sources:
  - title: "Ableton · Live 12 · MIDI Tools"
    url: "https://www.ableton.com/en/live-manual/12/midi-tools/"
---

# Recombine properties and Strum timing

In a MIDI clip’s `Transform` panel, Recombine redistributes existing values. Strum derives an onset offset from each note’s place in a chord.

1. Select notes, choose `Recombine` and target `Position`, `Pitch`, `Duration` or `Velocity`. Other properties stay with their notes.

2. `Shuffle` randomizes order, `Mirror` reverses it and `Rotate` cycles it. For Position, enable `Grid` to rotate by grid units instead of note count.

3. Select a chord and choose `Strum`. Set `Low` and `High` for the lowest and highest notes. Negative values lead and positive values lag.

![Low and high onset offsets](./assets/diagram.svg)

4. Each endpoint spans **−100% to +100%** of a grid division. Swap the endpoints to reverse the stroke.

5. At **0% Tension** the intermediate attacks are evenly spaced. Bend the curve to crowd one end. Apply with **⌘Enter** (**Ctrl+Enter**) when `Auto` is off.
