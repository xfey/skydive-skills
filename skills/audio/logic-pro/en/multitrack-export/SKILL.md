---
name: logic-pro-multitrack-export
title: "Export All Tracks and multi-output files"
description: "Render aligned tracks, separate instrument returns and control the processing printed into each file."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Export All Tracks as Audio Files", "Stems", "Multi Output"]
sources:
  - title: "Apple · Logic Pro · Export tracks as audio files"
    url: "https://support.apple.com/guide/logicpro/export-tracks-as-audio-files-lgcpb27f70f9/mac"
  - title: "Apple · Logic Pro · Create tracks for signal flow channel strips"
    url: "https://support.apple.com/guide/logicpro/create-tracks-for-signal-flow-channel-strips-lgcp15757aa8/mac"
---

# Export All Tracks and multi-output files

Track export creates individual files. A subgroup stem represents the combined sound at a chosen bus or output.

1. Press **⇧⌘E** (`File > Export > All Tracks as Audio Files`). For a subset select its tracks and use the numbered track command under `File > Export`.

2. Choose WAVE and a common bit depth. For a fixed start and end use selected-track export with `Range` set to the cycle. Include lead-in silence to keep offsets.

3. For multi-output instruments choose `One File per Track` to combine their outputs, or `One File per Channel Strip` for separate instrument aux returns.

![Common start and retained silence](./assets/diagram.svg)

4. `Bypass Effect Plug-ins` excludes inserts. Set `Include Volume/Pan Automation` according to the desired balance. `Include Audio Tail` can produce different end times.

5. Set `Normalize` to Off to preserve gain relationships. Drag track-number and track-name tokens into the filename pattern. Shared send effects need their own return or stem pass.
