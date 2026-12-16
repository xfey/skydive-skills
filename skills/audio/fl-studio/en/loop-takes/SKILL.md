---
name: fl-studio-loop-takes
title: "Loop recording and take lanes"
description: "Record aligned passes, control blend playback and avoid re-recording earlier takes."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Loop recording", "Blend recording", "Takes"]
sources:
  - title: "Image-Line · Audio Recording"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/recording_audio.htm"
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
---

# Loop recording and take lanes

1. In the Playlist (**F5**) link a row via `Track mode > Audio track`. In the Mixer (**F9**) select its hardware input, choose EXT pickup and arm disk recording. EXT excludes earlier clips returning through this insert.

2. Switch to SONG and **⌘-drag** (**Ctrl+drag**) the Playlist ruler over the take length. Enable Loop recording on the main toolbar.

3. Disable Blend recording to mute earlier passes as each loop repeats. Enable it for sound-on-sound playback. Blend controls what plays back, pickup controls what enters the file.

![Loop region → Fixed boundaries · Passes → Aligned clips · Comp → Unmuted slices](./assets/diagram.svg)

4. Choose Audio into the Playlist from Record, then play through the selection repeatedly. Stop and expand grouped tracks to inspect aligned take clips on their lanes.

5. Slice across take lanes with **C** and use **T** to leave one audible clip per section. Overlap chosen sections on one track for integrated crossfades.
