---
name: reaper-item-properties
title: "Item bounds, slip editing and playback rate"
description: "Change the audible source range independently of the item’s timeline position."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["F2", "Start in source", "Slip editing", "Loop source"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 134"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=134"
  - title: "REAPER Videos · Media Item Properties - Part 1"
    url: "https://www.reaper.fm/videos.php#2h7Z61V3u5w"
---

# Item bounds, slip editing and playback rate

1. Select an item and press **F2** for `Media Item Properties`. `Position` locates its left edge and `Length` sets the visible duration on the project timeline.

2. Drag an edge to trim. Moving the left edge forward also advances the source start. Drag the body normally to move both edges together.

3. **⌥-drag** (**Alt-drag**) the body to slip the audio inside stationary edges. To start later in the file, drag the waveform left or increase `Start in source` numerically.

![Slip within fixed edges](./assets/diagram.svg)

4. Enable `Loop source` to repeat the source when extending beyond its end. Disable it to expose only available source material.

5. **⌥-drag** (**Alt-drag**) an edge to stretch the contents with the boundary. A `Playback rate` of 2 consumes two seconds of source per timeline second.

6. Enable `Preserve pitch when changing rate` to decouple pitch and speed. With it off, doubling the rate raises pitch by an octave.
