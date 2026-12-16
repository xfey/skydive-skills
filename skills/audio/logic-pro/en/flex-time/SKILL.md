---
name: logic-pro-flex-time
title: "Flex Time algorithms and marker anchors"
description: "Choose a stretching method and confine a timing correction with one or three flex markers."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Flex Time", "Slicing", "Rhythmic", "Polyphonic"]
sources:
  - title: "Apple · Logic Pro · Flex Time algorithms and parameters"
    url: "https://support.apple.com/guide/logicpro/flex-time-algorithms-and-parameters-lgcpa77a4a3f/mac"
  - title: "Apple · Logic Pro · Time stretch using flex markers"
    url: "https://support.apple.com/guide/logicpro/time-stretch-using-flex-markers-lgcpdca9f4c5/mac"
  - title: "Apple · Logic Pro · Main Window Tracks"
    url: "https://support.apple.com/guide/logicpro/main-window-tracks-lgcpb99be9c5/mac"
---

# Flex Time algorithms and marker anchors

A transient marks a detected attack. A flex marker pins a position that bounds a stretch.

1. In Tracks choose `Edit > Show Flex Pitch/Time` (**⌘F** in 11, **F** in the 13 command table). Enable track Flex and open Flex Mode. `Automatic` analyzes the material for a suitable algorithm.

2. `Slicing` moves slices at attacks without stretching their interiors. Use `Fill Gaps` for spaces between hits. `Rhythmic` loops material between slices to sustain it.

3. Choose `Monophonic` for a single melodic line and `Polyphonic` for chords or full mixes. `Speed` links speed and pitch. `Tempophone` produces a granular effect.

![One marker and three-marker edits](./assets/diagram.svg)

4. Click the upper waveform half for one marker. Click the lower half for three, anchoring the neighboring transients as well.

5. Drag the middle marker right to stretch its left interval and compress the right. Drag vertically onto another track to snap to its highlighted transient.
