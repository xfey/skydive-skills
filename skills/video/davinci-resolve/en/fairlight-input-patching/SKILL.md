---
name: davinci-resolve-fairlight-input-patching
title: "Fairlight input patching, record arming and monitoring"
description: "Map physical inputs to track channels and control what is heard while armed, playing or recording."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Patch Input/Output", "Track Input", "Record Arm", "Input Monitor Style"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3753–3757"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3753"
---

# Fairlight input patching, record arming and monitoring

Patching routes audio to a track. Arming selects tracks for recording. Input Monitor Style changes the monitor feed independently of the patch.

1. On Fairlight (**Shift+7**), choose `Fairlight > Patch Input/Output`. Set Source to `Audio Inputs` and Destination to `Track Input`. Select a physical channel and a mono destination, then click `Patch`.

2. For stereo map the two inputs to left and right in order. Click **R** on the destination track header or mixer strip. Arming alone writes no audio.

3. In `Fairlight > Input Monitor Style`, Input always monitors live audio. Auto monitors the armed input while stopped and plays track content during playback.

![Physical input through track assignment and arming to recorded media](./assets/diagram.svg)

4. Record mode monitors the input only during recording. If the interface already provides direct monitoring, avoid a delayed second monitor path through Resolve.

5. Set **Shift+9** → `Capture and Playback > Capture > Save clips to` for the disk location. Select a Media Pool bin, park the playhead and click the transport’s Record button. **Space** stops recording.
