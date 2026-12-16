---
name: fl-studio-fruity-slicer
title: "Fruity Slicer beat dumps and timing"
description: "Map loop slices into a score and separate trigger timing from slice playback length."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Fruity Slicer", "Auto Dump", "Slice timing"]
sources:
  - title: "Image-Line · Fruity Slicer - Instrument"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Fruity%20Slicer.htm"
  - title: "Image-Line · Piano roll"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll.htm"
---

# Fruity Slicer beat dumps and timing

1. Open `Add > Fruity Slicer > Load sample`. Load a loop and open the slicing menu to choose a beat division or detection preset.

2. Hover over a slice to read its trigger note in the Hint Bar. Click Dump beat to piano roll to write the sequence at the original hit positions.

3. Open the dump menu for alternatives such as Quantize or Swing. Disable Auto Dump before further tempo or length edits to protect a manually reordered score.

![Source loop → Attack markers · Dump beat → Original onsets · Quantize → Even timing](./assets/diagram.svg)

4. In the Piano Roll (**F7**) change pitches to choose slices. On the plugin, PS shifts all slices up or down by up to 12 semitones. TS changes slice duration while preserving pitch.

5. Increase ATT to soften clicks at starts and DEC to fade endings. For gaps between triggers, lengthen slices with TS while leaving the Piano Roll timing fixed.
