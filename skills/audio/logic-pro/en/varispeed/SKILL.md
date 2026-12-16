---
name: logic-pro-varispeed
title: "Varispeed modes and resulting tempo"
description: "Scale project speed with pitch compensation, tape-style pitch change or external MIDI transposition."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Varispeed", "Speed Only", "Detune"]
sources:
  - title: "Apple · Logic Pro · Use Varispeed to alter the speed and pitch of audio"
    url: "https://support.apple.com/guide/logicpro/varispeed-alter-speed-pitch-audio-lgcp1cc678a7/mac"
  - title: "Apple · Logic Pro · Customize the control bar"
    url: "https://support.apple.com/guide/logicpro/customize-the-control-bar-lgcp5bdd6d9d/mac"
---

# Varispeed modes and resulting tempo

Varispeed scales the entire tempo map. The original LCD tempo field continues to show the unscaled tempo.

1. Control-click the control bar, choose `Customize Control Bar and Display`, set `LCD` to `Custom` and enable `Varispeed`. Click its button.

2. Click the upper display and choose `Speed Only`. Logic compensates for the pitch change at the master output.

3. `Varispeed (Speed and Pitch)` links speed and tuning. Doubling raises pitch by an octave and halving lowers it by one.

![Speed and pitch at 120 BPM](./assets/diagram.svg)

4. `Varispeed and MIDI` additionally transposes external MIDI tracks to the nearest semitone. Fractional tuning offsets can remain.

5. Click the lower unit to choose %, bpm, st or Hz. Drag vertically or double-click the value. The range is −50% to +100%, so 120 BPM at −25% plays at 90 BPM.
