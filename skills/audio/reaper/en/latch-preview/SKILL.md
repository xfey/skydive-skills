---
name: reaper-latch-preview
title: "Latch Preview and bounded writes"
description: "Audition several parameter changes together and commit only touched controls over a range."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Latch Preview", "Time selection", "Automation"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 366"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=366"
  - title: "REAPER Videos · Ducking with Latch Preview"
    url: "https://www.reaper.fm/videos.php#RTXEE-4a--0"
---

# Latch Preview and bounded writes

1. Drag a time selection across the intended automation span. Click the track automation button to activate and arm the target envelopes.

2. For an FX parameter move the knob, then choose `Param > Show track envelope`. Check its arm button in the envelope lane.

3. Right-click the automation button and choose `Latch Preview`. During playback adjust only the parameters that should be held at new values.

![Write touched values](./assets/diagram.svg)

4. Listen across the selection edges. The temporary values remain latched without replacing stored points. To discard them run `Automation: Clear all track envelope latches` in **?** > `Main`.

5. To commit instead, run `Automation: Write current values for actively-writing envelopes to time selection`. Each touched parameter takes its current value across the selected time.

6. The similarly named `all writing envelopes` action has a wider scope. Clear remaining latches and return to `Read` to hear the written transitions.
