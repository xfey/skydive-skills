---
name: ableton-live-piano-roll
title: "Piano roll grid and scale-aware editing"
description: "Adjust grid resolution, limit visible pitches and fit selected notes to the clip scale."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Piano Roll", "Fold to Scale", "Fit to Scale"]
sources:
  - title: "Ableton · Live 12 · Editing MIDI"
    url: "https://www.ableton.com/en/live-manual/12/editing-midi/#folding-and-scales"
  - title: "Ableton · Live 12 · Live Keyboard Shortcuts"
    url: "https://www.ableton.com/en/live-manual/12/live-keyboard-shortcuts/"
---

# Piano roll grid and scale-aware editing

Open a MIDI clip in the MIDI Note Editor. Grid controls affect time. Scale controls affect pitch rows and pitch-aware tools.

1. **⌘1/2** (**Ctrl+1/2**) narrows or widens the grid. **⌘3** (**Ctrl+3**) toggles triplets and **⌘4** (**Ctrl+4**) toggles snapping.

2. Use **⌘5** (**Ctrl+5**) for fixed versus zoom-adaptive spacing. Hold **⌘** (**Alt**) while dragging to bypass snapping.

3. Enable `Scale Mode` in Clip View and set root and scale. Press **K** in the editor for `Highlight Scale`. Existing notes keep their pitches.

![Time grid versus pitch changes](./assets/diagram.svg)

4. Press **G** for `Fold to Scale`. This limits visible rows for drawing, but rows containing out-of-scale notes remain visible.

5. In Pitch and Time Utilities, select notes and use `Fit to Scale` to move them to the nearest scale degree. Equal distances resolve downward. The button requires an active scale.
