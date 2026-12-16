---
name: reaper-multi-output-instruments
title: "Multi-output instruments and MIDI feeds"
description: "Build separate returns for instrument output pairs and address parts by MIDI channel."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["VSTi", "Multichannel", "Outputs", "MIDI"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 340"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=340"
  - title: "Cockos · REAPER User Guide 7.86 · p. 73"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=73"
---

# Multi-output instruments and MIDI feeds

1. Choose `Insert > Virtual instrument on new track…` and select a multi-output VSTi. Accept the routing prompt to create returns automatically.

2. For an existing instrument right-click its name in the track FX chain and choose `Build multichannel routing for output of selected FX…`. Run this once per setup.

3. Inspect `Route` on the instrument track. The generated sends map its output pairs 1/2, 3/4 and so on to 1/2 on separate tracks.

![One instrument, three returns](./assets/diagram.svg)

4. In the instrument’s internal mixer assign each part to a distinct output. If every part uses the first pair, the other returns remain silent.

5. On the host, check for a duplicate master path from 1/2 when a return already carries that pair. Adjust gain, pan and FX on each return.

6. For separate note tracks right-click the instrument and choose `Build 16 channels of MIDI routing to this track`. Match each part’s MIDI receive channel independently of its audio output pair.
