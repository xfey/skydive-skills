---
name: logic-pro-vca-faders
title: "VCA faders and audio subgroups"
description: "Move levels across different outputs and predict how grouped post-fader sends respond."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["VCA Fader", "Subgroup", "Post Fader"]
sources:
  - title: "Apple · Logic Pro · Use VCA groups"
    url: "https://support.apple.com/guide/logicpro/use-vca-groups-lgcp4d50f425/mac"
  - title: "Apple · Logic Pro · Create mix subgroups"
    url: "https://support.apple.com/guide/logicpro/create-mix-subgroups-lgcp8e8310ed/mac"
---

# VCA faders and audio subgroups

A VCA applies a common gain change to member strips. Audio still travels through each strip’s own output.

1. Press **X**, select Mixer strips and choose `Options > Create New VCA for Selected Channel Strips`. Rename the resulting VCA strip.

2. To assign more members, click each strip’s `VCA` slot and choose the existing fader. Choose `No VCA` to remove an assignment.

3. A −3 dB VCA move lowers every member by 3 dB while retaining their level differences. Members may feed different physical outputs.

![Shared control, separate audio](./assets/diagram.svg)

4. Member post-fader sends follow that change. Pre-fader cue sends stay independent. Moving only a downstream subgroup aux would leave upstream sends unchanged.

5. For compression of the combined waveform, route member outputs to a common bus and insert the effect on its aux. The VCA carries only control data.
