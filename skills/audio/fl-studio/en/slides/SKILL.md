---
name: fl-studio-slides
title: "Slide notes and portamento"
description: "Set glide duration, isolate voices by note color and bend third-party instruments."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Slide notes", "Portamento", "Pitch bend"]
sources:
  - title: "Image-Line · Piano roll"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll.htm"
  - title: "Image-Line · Keyboard & Mouse Shortcuts"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/basics_shortcuts.htm"
---

# Slide notes and portamento

1. Select a slide-compatible native instrument and press **F7**. Draw a normal sustained note, press **S** and draw a triangle-marked slide at the target pitch overlapping it.

2. The slide makes no sound alone. Its left edge starts the bend and its right edge sets arrival time. Extend the sounding note beyond that edge to hold the new pitch.

3. Match note colors to address one voice group. In a same-color chord the highest note determines the displacement and the other voices move by that interval.

![Held note → Sound source · Slide · S → Timed glide · Porta · O → Short transition](./assets/diagram.svg)

4. Press **S** again for ordinary notes. Toggle **O** for portamento, a short glide into the flagged sounding note from the previous pitch.

5. For VST/AU instruments automate Channel Pitch and match the wrapper pitch range in semitones to the synth’s bend range. Return the curve to center for unbent notes.
