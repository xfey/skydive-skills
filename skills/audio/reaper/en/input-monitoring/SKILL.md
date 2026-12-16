---
name: reaper-input-monitoring
title: "Record input, monitor and print track output"
description: "Separate the signal committed to disk from what passes through the monitor path."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Record", "Monitor", "Input FX", "Output"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 60"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=60"
  - title: "REAPER Videos · Audio Track - Recording Modes"
    url: "https://www.reaper.fm/videos.php#HqKjC0W9eLE"
---

# Record input, monitor and print track output

1. Open `Preferences > Audio > Device`. Select the interface and enable the required channel range where the driver offers first and last inputs.

2. Arm the track with the red record button. Right-click it and choose `Input: Mono` for one socket or `Input: Stereo` for a pair. A single mic on a stereo pair occupies only one side.

3. Choose `Record: input (audio or MIDI)`. Processing in `Input FX` is printed on recording. Ordinary track FX remain adjustable on playback.

![Recording points](./assets/diagram.svg)

4. Use the speaker button for `Monitor Input`. Turn monitoring off when listening directly through the interface to avoid hearing a second delayed signal.

5. `Record: disable (input monitoring only)` keeps the armed track available for live processing without creating a recorded item.

6. To capture processed sound select `Record: output` and choose stereo or mono. Check whether the variant is pre-fader. **⌘R** (**Ctrl+R**) starts recording, **Space** stops.
