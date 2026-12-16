---
name: logic-pro-session-players
title: "Session Player performance and rhythm following"
description: "Control density, dynamics and timing, borrow a rhythmic reference and convert a performance to MIDI."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Session Players", "Drummer", "Bass Player", "Keyboard Player"]
sources:
  - title: "Apple · Logic Pro · Edit a Session Player performance"
    url: "https://support.apple.com/guide/logicpro/edit-a-session-player-performance-lgcp74b34026/mac"
  - title: "Apple · Logic Pro · Follow rhythm of chords and other tracks"
    url: "https://support.apple.com/guide/logicpro/follow-rhythm-of-chords-and-other-tracks-lgcpca8dca3d/mac"
  - title: "Apple · Logic Pro · Convert Session Player regions into MIDI or pattern regions"
    url: "https://support.apple.com/guide/logicpro/convert-session-player-regions-midi-pattern-lgcpcde743bf/mac"
---

# Session Player performance and rhythm following

Player type determines the available patterns. Performance parameters belong to the selected region, so adjacent regions can differ.

1. Open New Tracks (**⌥⌘N**) and choose `Session Player`. Select a player and style. Double-click the resulting region for the Session Player Editor.

2. Use `Complexity` for rhythmic detail and `Intensity` for playing force. Change one while holding the other constant to separate density from dynamics.

3. Open `Patterns` for bass or keys, or the Kick and Snare patterns for Drummer. Under `Follow Rhythm Of` choose a reference track or enable Chords for chord-change accents.

![Density and playing force](./assets/diagram.svg)

4. `Swing` delays alternate eighths or sixteenths. Under `Details`, use Feel to push or pull against the beat and Humanize for individual timing variations.

5. For individual note edits, copy the region with **⌥-drag** and Control-click the copy. Choose `Convert > Convert to MIDI Region`. The original retains its player controls.
