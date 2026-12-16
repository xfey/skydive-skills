---
name: reaper-midi-recording
title: "MIDI overdub, replace, touch and latch"
description: "Choose which old notes survive recording gaps and the first incoming note."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["MIDI overdub", "Replace", "Touch", "Latch"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 73"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=73"
  - title: "REAPER Videos · MIDI Track Recording Modes"
    url: "https://www.reaper.fm/videos.php#9S89oKjUfvs"
---

# MIDI overdub, replace, touch and latch

1. Arm the instrument track. Right-click its record button, choose `Input: MIDI` and select the device and channel. Enable input monitoring to hear the instrument.

2. Open `Record: MIDI overdub/replace` for an in-project MIDI item. Start recording with **⌘R** (**Ctrl+R**). These modes edit existing MIDI content.

3. `Record: MIDI overdub` adds new notes while retaining old notes. With repeat on, each pass adds another layer to the pattern.

![Blue = new notes • green = existing](./assets/diagram.svg)

4. `Record: MIDI replace` clears existing notes across the recorded span on all channels, including gaps when no keys are held.

5. `Record: MIDI touch-replace` replaces overlapping material on the played channel while notes are held. Existing notes between touches survive.

6. `Record: MIDI latch-replace` starts replacing on the first incoming note for that channel and continues through rests until recording stops.
