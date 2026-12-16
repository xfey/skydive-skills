---
name: logic-pro-piano-roll-quantize
title: "Piano Roll timing and scale quantization"
description: "Correct selected note starts by a percentage and constrain pitches to a root and scale."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Piano Roll", "Time Quantize", "Scale Quantize", "Swing"]
sources:
  - title: "Apple · Logic Pro · Quantize the timing of notes"
    url: "https://support.apple.com/guide/logicpro/quantize-the-timing-of-notes-lgcpfa6e7f80/mac"
  - title: "Apple · Logic Pro · Quantize the pitch of notes"
    url: "https://support.apple.com/guide/logicpro/quantize-the-pitch-of-notes-lgcpf4f544d2/mac"
---

# Piano Roll timing and scale quantization

Time Quantize moves notes horizontally. Scale Quantize changes their pitches. Each can act on just the selected notes.

1. Select a MIDI region, press **P** and select notes in the Piano Roll. Choose `Time Quantize` in the local inspector. **Q** applies the current grid. Choose Off to restore the original timing.

2. Match the division to the shortest intended pulse. Use a triplet division for three equally spaced notes per beat so the middle onset stays between straight grid lines.

3. `Strength` at 100% moves each onset to its target. At 50%, a note 20 ticks late remains 10 ticks late.

![Moving a late onset to the grid](./assets/diagram.svg)

4. `Swing` at 50% divides pairs evenly. Raise it to delay the second subdivision in each pair, leaving the first on the beat.

5. For pitch correction select only the tonal notes and set the key and scale under `Scale Quantize`. Exclude intentional chromatic passing notes from the selection.
