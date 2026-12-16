---
name: logic-pro-quick-sampler-slicing
title: "Quick Sampler slicing and MIDI reconstruction"
description: "Set slice boundaries, assign them to keys and copy the source rhythm to a MIDI region."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Quick Sampler", "Slice", "Transient", "Copy MIDI Pattern"]
sources:
  - title: "Apple · Logic Pro · Add audio to Quick Sampler"
    url: "https://support.apple.com/guide/logicpro/add-audio-to-quick-sampler-lgcpc1e3525a/mac"
  - title: "Apple · Logic Pro · Slice mode"
    url: "https://support.apple.com/guide/logicpro/slice-mode-lgcp18515788/mac"
---

# Quick Sampler slicing and MIDI reconstruction

Quick Sampler divides one sample into key-triggered slices. The slice markers determine both the attacks and the reconstructed rhythm.

1. Load `Quick Sampler` in an Instrument slot. Drag audio onto `Original` to retain tuning and length or `Optimized` for automatic analysis. Select `Slice`.

2. Choose `Transient` and raise Sensitivity for more markers. `Beat Divisions` uses rhythmic values, `Equal Divisions` a fixed count and `Manual` hand-placed cuts.

3. Drag yellow markers to correct attacks. Click the play icon at a marker’s base to audition that slice. Blue markers bound the whole playable sample.

![Slice markers mapped from C1](./assets/diagram.svg)

4. Set `Start Key` and choose Chromatic, White or Black mapping. `Gate` makes release respond to key-up. `Play to End` lets a slice run to the sample end marker.

5. Choose `Action > Copy MIDI Pattern` and paste onto the Quick Sampler track at the playhead. Reorder those notes to retrigger slices in a new sequence.
