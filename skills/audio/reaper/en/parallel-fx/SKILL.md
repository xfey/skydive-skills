---
name: reaper-parallel-fx
title: "Parallel FX rows and summed outputs"
description: "Split a chain at adjacent plug-ins and control the level entering the next serial stage."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Parallel FX", "Merge MIDI", "Wet", "Gain"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 116"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=116"
  - title: "REAPER Videos · Parallel FX on the Same Track"
    url: "https://www.reaper.fm/videos.php#jep4qzrZIo0"
---

# Parallel FX rows and summed outputs

1. Open a track `FX` chain and insert A, B and C in order. Initially B processes A’s output and C processes B’s output.

2. Right-click B and enable `Run selected FX in parallel with previous FX`. Check the parallel indicator beside B in the list.

3. Now A and B receive the same upstream signal. Their outputs sum on shared channels before the first following serial effect C.

![B runs alongside A](./assets/diagram.svg)

4. Use branch output trims to balance levels. Two identical unity-gain paths in phase sum to about +6 dB. A partly dry branch can reintroduce that common signal.

5. When MIDI processors return complementary event sets use `Run selected FX in parallel with previous FX (merge MIDI)`. Passing the same notes down both paths can duplicate events.

6. Turn off the parallel option on B to restore serial flow. To run several processors per branch, put each serial chain in its own `Container` and parallel the containers.
