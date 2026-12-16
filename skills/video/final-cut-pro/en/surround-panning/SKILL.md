---
name: final-cut-pro-surround-panning
title: "Stereo balance and surround panning"
description: "Position a source in the mix and automate a move between speakers."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Pan Mode", "5.1 surround", "keyframes"]
sources:
  - title: "Apple · Pan audio"
    url: "https://support.apple.com/guide/final-cut-pro/pan-audio-verc1fabcd8/mac"
  - title: "Apple · Configure audio channels"
    url: "https://support.apple.com/guide/final-cut-pro/configure-audio-channels-verc1fab5f6/mac"
  - title: "Apple · Keyframe audio effects"
    url: "https://support.apple.com/guide/final-cut-pro/keyframe-audio-effects-ver717f5914/mac"
---

# Stereo balance and surround panning

Channel configuration describes the recording. Pan mode determines the distribution to output speakers.

1. In `Audio inspector > Pan > Mode` choose `Stereo Left/Right`. Move Pan Amount from −100 at left through 0 at center to +100 at right.

2. For a 5.1 project choose a surround preset. Basic Surround respects default channel positions. Dialogue directs more signal toward the center speaker.

![Output positioning · Stereo / 5.1 surround / Center](./assets/diagram.svg)

3. Open the surround panner to position the source. For Dialogue, raising Amount toward 100 concentrates more sound in the center.

4. Click the diamond for the pan parameter, move the playhead and set the second position. Use **⌃A** to adjust keyframe timing and **⇧⌘8** to inspect channel levels.
