---
name: reaper-audio-modulation
title: "Audio-driven parameter modulation"
description: "Map a sidechain’s level range to a plug-in control and smooth the response."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Parameter modulation", "Audio control signal", "Sidechain"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 396"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=396"
  - title: "REAPER Videos · FX Chains for Parameter Modulation"
    url: "https://www.reaper.fm/videos.php#v3itkh9vQJE"
---

# Audio-driven parameter modulation

1. On the receiving track open `Route` and set four channels. Send the control track’s audio 1/2 to 3/4 here, keeping the program on 1/2.

2. Touch the target FX control. In **?** > `Main` run `FX: Show parameter modulation/link for last touched FX parameter`. Set the baseline with modulation enabled.

3. Enable `Audio control signal (sidechain)` and choose channels 3/4. Selecting 1/2 makes the program itself drive the parameter.

![Negative modulation](./assets/diagram.svg)

4. Set minimum and maximum input levels around the useful detector range. Signals below the minimum give the low end of the response and signals above the maximum saturate it.

5. Use negative `Direction` to lower the target on louder input. Set `Strength` for the maximum change and bend the response curve to weight quieter signals.

6. Increase `Attack` to ignore brief spikes and `Release` to slow the return. An active parameter envelope supplies a moving baseline.
