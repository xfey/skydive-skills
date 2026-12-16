---
name: logic-pro-autopunch-recording
title: "Autopunch inside a longer cycle"
description: "Separate the repeated playback range from the shorter interval recorded on each pass."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Autopunch", "Cycle", "Locators"]
sources:
  - title: "Apple · Logic Pro · Punch in and out of audio recordings"
    url: "https://support.apple.com/guide/logicpro/punch-in-and-out-of-audio-recordings-lgcpb19bfd0d/mac"
  - title: "Apple · Logic Pro · Record multiple audio takes"
    url: "https://support.apple.com/guide/logicpro/record-multiple-audio-takes-lgcpb19806af/mac"
---

# Autopunch inside a longer cycle

Cycle supplies listening time before and after the edit. The red punch locators delimit the new region.

1. Arm the audio track with **R** in its header. Press **C** and drag the yellow cycle strip across the full playback range.

2. Press **⌃⌥⌘P** for Autopunch or Control-click the control bar and add the Autopunch button under `Customize Control Bar and Display`.

3. Drag in the middle third of the ruler to draw the red range. Drag each end to refine punch-in and punch-out independently.

![Independent locator pairs](./assets/diagram.svg)

4. Press **R** to start recording. Playback covers the lead-in, recording enters and exits at the red edges and the cycle returns to its left locator.

5. For separate passes choose `Logic Pro > Settings > Recording > Overlapping Track Recordings > Audio Cycle On > Create Take Folder`.
