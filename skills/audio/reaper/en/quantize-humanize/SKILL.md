---
name: reaper-quantize-humanize
title: "Quantize strength and humanize bias"
description: "Correct note starts or ends, then vary timing and velocity independently."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Quantize", "Humanize", "Strength", "Swing"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 261"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=261"
  - title: "REAPER Videos · Quantizing MIDI"
    url: "https://www.reaper.fm/videos.php#lyDSCKfr2uc"
---

# Quantize strength and humanize bias

1. With focus in the MIDI editor, select notes and press **Q** for `Edit > Quantize…`. Set the scope to selected notes to leave unrelated CC events alone.

2. Use `Use grid` for the editor spacing or `Manual` to set the quantize division separately. Pick a triplet division for three equal steps per beat.

3. Choose `Position` to move onsets while preserving duration. Quantizing note ends moves releases to grid lines. Quantizing lengths rounds durations.

![Move halfway to the beat](./assets/diagram.svg)

4. At 50% `Strength` a note 20 ms late moves 10 ms toward its target. Use `Bypass` to compare the preview with the input before accepting.

5. Press **H** for `Edit > Humanize…`. Limit the operation to selected notes. Set timing to zero to vary only velocity, or velocity to zero for timing alone.

6. Adjust `Timing bias` toward early or late placement. Click `New random seed` to audition another variation before confirming.
