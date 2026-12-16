---
name: reaper-tempo-timebase
title: "Tempo markers, meter and audio timebases"
description: "Choose what stays fixed when beats move against elapsed time."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Timebase", "Tempo map", "Time signature", "BPM"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 200"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=200"
  - title: "REAPER Videos · Creating a Tempo Map"
    url: "https://www.reaper.fm/videos.php#sjT9WuC1Zc0"
---

# Tempo markers, meter and audio timebases

1. Open `File > Project settings…` with **⌥Return** (**Alt+Enter**). Set the timebase for items, envelopes and markers separately from the tempo envelope.

2. For audio, `Time` keeps starts and durations in seconds. Use it on a reference recording when building a tempo map around the performance.

3. `Beats (position only)` moves starts with the beat grid but preserves audio duration. `Beats (position, length, rate)` adjusts playback rate as well.

![Tempo doubles • same audio](./assets/diagram.svg)

4. Override one item with **F2** > `Item timebase`. `Beats (auto-stretch at tempo changes)` uses stretch markers to accommodate tempo steps within audio.

5. Position the cursor and press **⇧C** (**Shift+C**) to open `Edit Tempo/Time Signature Marker`. Set BPM or enable `Set time signature` to change meter at a bar line.

6. Double-click the earlier of two tempo markers and enable `Gradually transition tempo to next marker` for a ramp. With it off, tempo holds until the next marker.
