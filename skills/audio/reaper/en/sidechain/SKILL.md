---
name: reaper-sidechain
title: "ReaComp sidechain on channels 3/4"
description: "Feed a detector from another track while compressing only the program pair."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["ReaComp", "Sidechain", "Auxiliary", "Detector"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 343"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=343"
  - title: "REAPER Videos · Drag and Drop Sidechains"
    url: "https://www.reaper.fm/videos.php#qL7qRzFGrkI"
  - title: "Cockos · REAPER User Guide 7.86 · p. 342"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=342"
---

# ReaComp sidechain on channels 3/4

1. Add `ReaComp` to the track whose level should fall. Set that track’s `Route > Track channels` to at least four.

2. Drag the trigger track’s `Route` onto the receiving track panel. In the send map `Audio` 1/2 to 3/4 and set `MIDI` to `None`.

3. Choose `Pre-Fader (Post-FX)` for consistent triggering across fader moves or `Post-Fader (Post-Pan)` to make the trigger follow the mix.

![Two inputs, one output](./assets/diagram.svg)

4. Open ReaComp’s pin connector. Main inputs should read 1/2, auxiliary inputs 3/4 and the stereo outputs should write to 1/2.

5. Set `Detector input` to `Auxiliary Input L+R`. Lower `Threshold` below trigger peaks and raise `Ratio` above 1:1. Watch gain reduction while the trigger plays.

6. Shorten `Attack` for a faster dip. Lengthen `Release` for a slower recovery. Keep the receiving track’s parent output on 1/2 so the key stays separate.
