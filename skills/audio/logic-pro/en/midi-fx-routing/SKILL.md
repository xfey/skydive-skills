---
name: logic-pro-midi-fx-routing
title: "MIDI FX order and recording the processed output"
description: "Place a MIDI recording point after selected plug-ins and route generated notes to another instrument track."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["MIDI FX", "Record MIDI to Track Here", "Internal MIDI In"]
sources:
  - title: "Apple · Logic Pro · Use MIDI plug-ins"
    url: "https://support.apple.com/guide/logicpro/use-midi-plug-ins-lgcef1c11e8f/mac"
  - title: "Apple · Logic Pro · Route MIDI internally to software instrument tracks"
    url: "https://support.apple.com/guide/logicpro/route-midi-internally-software-instrument-lgcp1efa7c4d/mac"
---

# MIDI FX order and recording the processed output

MIDI FX process events before the instrument produces audio. The position of the recording point determines which transformations become notes.

1. Press **X**. On a software instrument strip insert `Chord Trigger` then `Arpeggiator` in the MIDI FX slots above the instrument.

2. The upper effect generates a chord and the lower breaks it into notes. Reverse them to generate a chord at each arpeggiated step.

3. Click the arrows on the last effect to capture and choose `Record MIDI to Track Here`. Two yellow triangles mark the point immediately below it.

![MIDI recording point](./assets/diagram.svg)

4. Record with **R**. Effects below the triangles stay live and their output is excluded from the region. Select the same menu command again to remove the point.

5. For a separate destination choose the source under `Track inspector > Internal MIDI In > MIDI to Track` on the receiving instrument track. Arm the receiving track.
