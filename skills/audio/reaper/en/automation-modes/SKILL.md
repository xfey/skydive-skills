---
name: reaper-automation-modes
title: "Automation modes and fader release"
description: "Determine when an armed envelope starts writing and what survives after release."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Trim/Read", "Touch", "Latch", "Write"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 365"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=365"
  - title: "REAPER Videos · Best Ways to Switch Automation Modes"
    url: "https://www.reaper.fm/videos.php#JHGGZiXUnqI"
---

# Automation modes and fader release

1. Right-click the track automation button to choose its mode. Left-click to open the envelope list and arm the parameters to record.

2. `Trim/Read` plays the envelope with a separate static fader adjustment. `Read` moves the control with automation. Neither records a new ride.

3. In `Touch` start playback with **Space** and move an armed control. Release it to return to the previous curve. Hardware lacking touch sensing can respond differently.

![Release halfway through](./assets/diagram.svg)

4. `Latch` starts writing on first adjustment and continues writing the last value after release until stopped or unlatched.

5. `Latch Preview` holds changed values for audition without writing points. A separate write action commits the preview to a chosen range.

6. `Write` replaces armed envelopes from playback start, including untouched controls. After stopping check the mode and return to `Read` or `Trim/Read` for playback.
