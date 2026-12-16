---
name: logic-pro-track-freeze
title: "Track Freeze render points and editable inserts"
description: "Cache the instrument or the full pre-fader signal and identify which processing remains live."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Freeze", "Source Only", "Pre Fader"]
sources:
  - title: "Apple · Logic Pro · Freeze tracks"
    url: "https://support.apple.com/guide/logicpro/freeze-tracks-lgcpf1cbfd51/mac"
  - title: "Apple · Logic Pro · Edit track parameters"
    url: "https://support.apple.com/guide/logicpro/edit-track-parameters-lgcpfe5986f5/mac"
---

# Track Freeze render points and editable inserts

Freeze substitutes a temporary render for live processing. The render point determines which controls remain editable.

1. Press **⌥T** (`Track > Configure Track Header`) and enable `Freeze`. Click the snowflake on the required tracks.

2. Press **I** and expand the Track inspector. Set `Freeze Mode > Source Only` for a green button. This caches the instrument or Flex processing and keeps audio effects live.

3. `Pre Fader` turns the button blue and prints insert effects too. Volume and pan remain available downstream.

![Freeze points in a channel strip](./assets/diagram.svg)

4. Press **Space** to start playback and generate freeze files. Drag vertically across snowflake buttons to put several tracks into the same state.

5. Click the snowflake again to edit cached notes, Flex markers or printed inserts. Freeze again on playback after changing the source.
