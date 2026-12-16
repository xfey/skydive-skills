---
name: fl-studio-note-levels
title: "Note lanes and Randomizer humanization"
description: "Edit velocity, pan and fine pitch by note and vary levels without replacing the melody."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Randomizer", "Humanize", "Velocity", "Fine pitch"]
sources:
  - title: "Image-Line · Piano roll"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll.htm"
  - title: "Image-Line · Piano Roll Randomize Tool"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll_random.htm"
  - title: "Image-Line · Piano roll Scale Tool"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll_scale.htm"
---

# Note lanes and Randomizer humanization

1. In the Piano Roll (**F7**), drag up the lower divider. Open the control selector at left and choose `Note velocity`, `Note pan` or `Note fine pitch`. Each bar follows a note start.

2. Select one voice before dragging bars to isolate stacked notes. Double-click a note for individual properties. Pan and pitch center positions are neutral.

3. Use `Tools > Scale levels` (**⌥X**, **Alt+X**) to multiply values or add an offset across the selection. Reducing the multiplier compresses the range.

![Velocity → Accent contour · Humanize → Small variations · Pan → Center reference](./assets/diagram.svg)

4. For humanization open `Tools > Randomize` (**⌥R**, **Alt+R**). Disable Pattern, enable Levels and turn up VEL slightly. Leave Reset before processing off to retain accents.

5. Choose Bipolar for changes above and below existing values. Step through Levels seeds, then Accept. A plugin may ignore per-note pan or fine pitch.
