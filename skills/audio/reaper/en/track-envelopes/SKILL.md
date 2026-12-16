---
name: reaper-track-envelopes
title: "Track envelopes before and after FX"
description: "Set the gain entering a processor separately from the level reaching the mix."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Volume (Pre-FX)", "Trim Volume", "Envelope points"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 362"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=362"
  - title: "REAPER Videos · The Automation Basics"
    url: "https://www.reaper.fm/videos.php#IBPIjLLnDhk"
---

# Track envelopes before and after FX

1. Click the track’s automation button, often labeled `Trim`. Enable the envelope and its visibility in `Track Envelopes`. **V** toggles the selected track’s volume envelope.

2. `Volume (Pre-FX)` changes signal level before the insert chain. Lowering peaks here changes how hard a compressor or saturator is driven.

3. `Volume` acts after track FX. Use it to ride the processed sound while leaving the compressor input unchanged. Pre-fader sends remain independent.

![Where volume acts](./assets/diagram.svg)

4. `Trim Volume` provides an additional gain curve over the existing ride. A flat −2 dB trim lowers the result by 2 dB throughout.

5. **⇧-click** (**Shift-click**) a line to add points. Drag the segment between two points to offset both, or **⌘-drag** (**Ctrl-drag**) to draw freehand.

6. Right-click a point for shape and value options. Toggle `Options > Envelope points > Move envelope points with media items` to decide whether a media move carries the automation.
