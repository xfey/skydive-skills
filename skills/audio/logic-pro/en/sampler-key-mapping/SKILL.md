---
name: logic-pro-sampler-key-mapping
title: "Sampler key ranges and velocity layers"
description: "Map multiple samples by pitch and velocity and control how overlapping zones respond."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Sampler", "Mapping", "Zone", "Root Key"]
sources:
  - title: "Apple · Logic Pro · Use the Key Mapping Editor"
    url: "https://support.apple.com/guide/logicpro/use-the-key-mapping-editor-lgsifc861598/mac"
  - title: "Apple · Logic Pro · Create zones with drag and drop"
    url: "https://support.apple.com/guide/logicpro/create-zones-with-drag-and-drop-lgsifc8654f8/mac"
  - title: "Apple · Logic Pro · Graphically edit zones and groups"
    url: "https://support.apple.com/guide/logicpro/graphically-edit-zones-and-groups-lgsifc862585/mac"
---

# Sampler key ranges and velocity layers

A Sampler zone pairs an audio file with a rectangle in the key map. Horizontal position is note number and vertical position is velocity.

1. Load `Sampler` in the Instrument slot. Open `Mapping` and show the Key Mapping Editor. Drag samples from Finder above the keyboard to create zones.

2. Select a zone and set its root key to the recorded pitch. With pitch tracking on, playing one octave above the root transposes playback up 12 semitones.

3. Drag left and right zone edges to define the lowest and highest triggering keys. Moving a boundary changes coverage independently of the sample start point.

![Velocity layers over key ranges](./assets/diagram.svg)

4. Stack zones over the same key range. Drag their horizontal edges to give one velocities 1–63 and another 64–127. A gap leaves silent velocities.

5. Overlapping zones can trigger together. For an unintended double attack, compare both key and velocity bounds. Use `Zone` to trim the selected sample itself.
