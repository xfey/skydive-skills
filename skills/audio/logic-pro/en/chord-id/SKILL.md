---
name: logic-pro-chord-id
title: "Chord ID detection and global chord groups"
description: "Analyze audio or MIDI for harmony and decide when to publish the result to the Chord track."
app: logic-pro
app_name: "Logic Pro"
app_version: "12–13"
category: audio
lang: en
os: [macos]
tags: ["Chord ID", "Analyze Chords", "Chord Groups"]
sources:
  - title: "Apple · Logic Pro · Analyze the chords in audio or MIDI regions in Logic Pro for Mac"
    url: "https://support.apple.com/guide/logicpro/analyze-chords-audio-midi-regions-logic-pro-lgcp4993e80c/mac"
  - title: "Apple · Logic Pro · Edit chords"
    url: "https://support.apple.com/guide/logicpro/edit-chords-lgcp5bdc8ead/mac"
  - title: "Apple · Logic Pro · What’s new in Logic Pro 12"
    url: "https://support.apple.com/guide/logicpro/whats-new-in-logic-pro-12-lgcp022a8b80/mac"
---

# Chord ID detection and global chord groups

Logic Pro 12 introduced Chord ID. Analysis can attach chords to a region before they become part of the shared harmonic grid.

1. Select an audio or MIDI region in Tracks. Control-click it and choose `Chords > Analyze Chords` to store the result with that region.

2. To share those changes choose `Chords > Apply Region Chords to Chord Track` from the region shortcut menu. The events appear at the region’s timeline position.

3. For direct analysis choose `Track > Global Tracks > Show Chord Track` and drag regions onto that lane. Each region produces a separate chord group.

![Two ways to analyze a region](./assets/diagram.svg)

4. In 12.3 and later, a cycle limits which detected chords are added when dropping onto the Chord track. Press **C** to disable an active cycle before transferring the full region.

5. Control-click a detected chord and choose `Edit Chord` to change the root, quality or bass. Players set to follow the global Chord track use these corrections.
