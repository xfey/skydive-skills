---
name: ableton-live-note-probability
title: "Velocity deviation and Chance groups"
description: "Set per-note velocity ranges and make notes play together or as mutually exclusive choices."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Velocity Deviation", "Chance", "Play One"]
sources:
  - title: "Ableton · Live 12 · Editing MIDI"
    url: "https://www.ableton.com/en/live-manual/12/editing-midi/"
---

# Velocity deviation and Chance groups

Velocity affects a played note. Chance decides whether an event occurs on each pass.

1. Open the Velocity Editor below the piano roll. Drag a marker vertically or select notes and type a value followed by **Enter**.

2. Adjust `Velocity Deviation` or **⌘-drag** (**Ctrl+drag**) from a marker. A base of **60** with **+20** draws a new value from **60–80** each pass.

3. Negative deviation extends the range downward. Double-click a ranged marker to zero the deviation.

![Strength versus probability](./assets/diagram.svg)

4. Open `Chance` from the clip toolbar’s lane menu and drag markers between **0%** and **100%**.

5. Select notes and choose `Play All` for one shared decision (diamond) or `Play One` for one random member when triggered (triangle). Right-click the group marker to switch.
