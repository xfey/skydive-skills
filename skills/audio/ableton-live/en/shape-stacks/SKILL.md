---
name: ableton-live-shape-stacks
title: "Shape contours and Stacks chord voicings"
description: "Draw a pitch contour or edit chord types, inversions and offsets within a generated progression."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Generate", "Shape", "Stacks"]
sources:
  - title: "Ableton · Live 12 · MIDI Tools"
    url: "https://www.ableton.com/en/live-manual/12/midi-tools/"
---

# Shape contours and Stacks chord voicings

Choose `Generate` in a MIDI clip. Select time to confine generation, otherwise the pattern fills the loop. Overlapping material can be replaced.

1. In `Shape` draw a contour or choose a preset. Bound the register with `Pitch`. **⌥-drag** (**Alt+drag**) in the display to select time.

2. `Rate` sets minimum length, `Tie` joins notes probabilistically and `Density` thins the contour. `Jitter` varies pitch inside the specified bounds.

3. In `Stacks` select a chord diagram. Drag vertically or press **⌘↑/↓** (**Ctrl+↑/↓**) to change its type. Hover to read the chord in the status bar.

![Contour and voicing](./assets/diagram.svg)

4. Use `Inversion` to reposition voices. `Duration` and `Offset` adjust in eighths of the original chord length.

5. Settings follow the selected chord. With `Auto` disabled press **⌘Enter** (**Ctrl+Enter**) to write the progression.
