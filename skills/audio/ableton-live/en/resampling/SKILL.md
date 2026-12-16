---
name: ableton-live-resampling
title: "Resampling the Main output"
description: "Record the current mix internally or isolate one track at a specific routing point."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Resampling", "Main", "Audio From"]
sources:
  - title: "Ableton · Live 12 · Routing and I/O"
    url: "https://www.ableton.com/en/live-manual/12/routing-and-i-o/#resampling"
  - title: "Ableton · Live 12 · Recording New Clips"
    url: "https://www.ableton.com/en/live-manual/12/recording-new-clips/"
---

# Resampling the Main output

`Resampling` captures the signal reaching Main in real time, including processing on Main. The recording track’s own output is suppressed during capture.

1. Insert an audio track with **⌘T** (**Ctrl+T**). Expose I/O and choose `Audio From > Resampling`.

2. Set monitoring to `Off` and arm the recorder. Set source solos and mutes according to which signals should reach Main.

3. Click the record button in an empty Session slot, or start Arrangement recording over the required interval.

![What reaches the recorder?](./assets/diagram.svg)

4. Stop and disarm. During playback the recorded clip goes through its destination again. Route around Main processing if it would be applied twice.

5. For one isolated source select that track under `Audio From` and a tap such as `Post FX`. Resampled files live in `Samples/Recorded` after saving the project.
