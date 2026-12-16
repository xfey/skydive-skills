---
name: reaper-spectral-edits
title: "Spectral peaks and time-limited frequency edits"
description: "Find a narrow band on the spectrogram and attenuate it only during a selected interval."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Spectral peaks", "Spectrogram", "Spectral edits", "FFT"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 154"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=154"
  - title: "REAPER Videos · Spectral Editing"
    url: "https://www.reaper.fm/videos.php#vSBO_VC9q3E"
---

# Spectral peaks and time-limited frequency edits

1. Choose `Options > Peaks display mode > Spectral peaks` to color peaks by dominant frequency. This display change leaves playback untouched.

2. For simultaneous frequencies, right-click an audio item and choose `Spectral edits > Always show spectrogram`. Time runs horizontally and frequency rises vertically.

3. Make a time selection over the sound and choose `Spectral edits > Add spectral edit to item`. Select the new box by its edge or center bar to expose the controls.

![Time × frequency](./assets/diagram.svg)

4. Drag left and right edges to refine timing. Pull the top and bottom inward to isolate a band. Solo the edit to hear the selected energy.

5. Turn down gain to create a local notch. Soften transitions with time and frequency fades. Bypass the edit to compare surrounding detail.

6. Right-click the edit for FFT size. Larger windows resolve closer frequencies but spread short attacks over more time. Smaller windows follow rapid changes more closely.
