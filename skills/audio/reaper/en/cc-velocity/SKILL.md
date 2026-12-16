---
name: reaper-cc-velocity
title: "Velocity bars and continuous controller curves"
description: "Edit note attacks separately from expression, sustain and pitch bend messages."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Velocity", "CC lanes", "Pitch bend", "Bézier"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 249"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=249"
  - title: "REAPER Videos · Editing MIDI Drum Velocity"
    url: "https://www.reaper.fm/videos.php#gEGpYf5gUNY"
---

# Velocity bars and continuous controller curves

1. Double-click a MIDI item. Below the piano roll choose `Velocity` in the left lane selector. Drag the divider upward for finer control.

2. Drag a velocity bar vertically to change its note’s attack value from 1 to 127. Select notes first to target a subset when several start together.

3. Use the lane’s plus button to display another controller, such as CC11 expression. Its events carry a channel and time independently of note starts.

![Controller shapes](./assets/diagram.svg)

4. Double-click in a CC lane to insert a point. **⇧-click** (**Shift-click**) an existing line to add a point and **⌥-click** (**Alt-click**) a point to remove it.

5. Right-click selected CC points to choose a segment shape. Use square steps for CC64 sustain, where 64–127 conventionally means down, and linear or Bézier for ramps.

6. Choose `Pitch` for pitch bend and return the curve to center after a bend. The receiving instrument sets the bend range in semitones.
