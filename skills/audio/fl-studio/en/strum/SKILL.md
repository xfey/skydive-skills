---
name: fl-studio-strum
title: "Strumizer timing and velocity"
description: "Spread chord attacks in either direction and shape releases independently."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Strumizer", "Velocity", "Preserve end"]
sources:
  - title: "Image-Line · Piano roll Strum Tool"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll_strum.htm"
  - title: "Image-Line · Piano roll Menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll_menu.htm"
---

# Strumizer timing and velocity

1. In the Piano Roll (**F7**) select stacked notes and choose `Tools > Strum` (**⌥S**, **Alt+S**). Start > Time offsets the attacks within each chord.

2. Positive Time starts at the lowest note, negative at the highest. Positive Tension accelerates across the chord. Negative values slow the sequence.

3. Start > Velocity sets the accent across the stroke. A positive amount softens successive attacks. Its own Tension shapes the rate of change.

![Positive → Low to high · Negative → High to low · Preserve end → Common release](./assets/diagram.svg)

4. Enable Preserve end to shorten later notes against the original cutoff. End > Time can still stagger those releases independently.

5. Use Alternate direction to reverse every other chord. Chop chords splits overlaps at fresh chords so each gets another stroke. Accept applies the result.
