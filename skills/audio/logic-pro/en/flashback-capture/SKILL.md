---
name: logic-pro-flashback-capture
title: "Flashback Capture buffers for MIDI and audio"
description: "Recover a recent performance with Shift-R and distinguish stopped MIDI capture from playback-only audio capture."
app: logic-pro
app_name: "Logic Pro"
app_version: "11.2–13"
category: audio
lang: en
os: [macos]
tags: ["Flashback Capture", "Capture Recording", "MIDI"]
sources:
  - title: "Apple · Logic Pro · Capture your most recent MIDI performance"
    url: "https://support.apple.com/guide/logicpro/capture-your-most-recent-midi-performance-lgcpdc0bf889/mac"
  - title: "Apple · Logic Pro · Capture a recent audio performance"
    url: "https://support.apple.com/guide/logicpro/capture-a-recent-audio-performance-lgcpa5d2f9b8/mac"
---

# Flashback Capture buffers for MIDI and audio

In versions with Flashback Capture, **⇧R** places buffered input into a region even if Record was never pressed.

1. Focus a software instrument track and play MIDI. Press **⇧R** or Control-click Record and choose `Flashback Capture`. Earlier MIDI-only versions use `Capture Recording`.

2. During playback Logic collects notes and controller messages. With Cycle active each pass containing events can produce a separate take.

3. Stopped MIDI capture discards earlier events after a 20-second pause. After shorter gaps of at least 1.5 bars, drag the region’s left edge back to reveal hidden notes.

![Input captured by transport state](./assets/diagram.svg)

4. For audio, focus the track with the intended input and start playback. Audio capture requires incoming sound and at least four seconds of playback. The buffer holds up to one minute.

5. Stop, select the destination audio track and press **⇧R**. The region appears at the detected input time. Changing tracks now cannot change the input pair already captured.
