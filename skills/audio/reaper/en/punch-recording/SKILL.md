---
name: reaper-punch-recording
title: "Auto punch by time selection or item"
description: "Set independent playback and recording boundaries and recover extra material at the edges."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Auto punch", "Loop", "Record mode"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 65"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=65"
  - title: "REAPER Videos · Recording Modes (Punching)"
    url: "https://www.reaper.fm/videos.php#bjb8G6jnkUo"
---

# Auto punch by time selection or item

1. Right-click the transport record button or use `Options > Record mode: time selection auto punch`. Drag in an empty part of the arrange view to mark the replacement span.

2. To hear more on each pass, turn off `Options > Loop points linked to time selection`. Drag on the ruler for a wider loop and enable repeat with **R**.

3. Arm the target and start before the left boundary with **⌘R** (**Ctrl+R**). REAPER exposes the new recording inside the time selection.

![Punch boundaries](./assets/diagram.svg)

4. Stop after the right edge. With normal non-destructive recording, trim the new item outward to expose audio captured either side while recording was running.

5. For separate windows, select the target items on the armed track and choose `Options > Record mode: auto-punch selected items`. Their edges define the punch points.

6. `Options > Overlapping recording behavior` determines how passes stack. Return to `Record mode: normal` to record across the full pass.
