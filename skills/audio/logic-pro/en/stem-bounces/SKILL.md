---
name: logic-pro-stem-bounces
title: "Subgroup stems and shared effect returns"
description: "Print group processing and shared ambience in separate aligned passes while retaining sidechain triggers."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Stems", "Aux", "Bus", "Solo", "Bounce"]
sources:
  - title: "Apple · Logic Pro · Create mix subgroups"
    url: "https://support.apple.com/guide/logicpro/create-mix-subgroups-lgcp8e8310ed/mac"
  - title: "Apple · Logic Pro · Bounce a project to an audio file"
    url: "https://support.apple.com/guide/logicpro/bounce-a-project-to-an-audio-file-lgcp785a41c3/mac"
  - title: "Apple · Logic Pro · Create tracks for signal flow channel strips"
    url: "https://support.apple.com/guide/logicpro/create-tracks-for-signal-flow-channel-strips-lgcp15757aa8/mac"
  - title: "Why Logic Pro Rules · Exporting send effects"
    url: "https://whylogicprorules.com/export-send-auxiliary-effects/"
---

# Subgroup stems and shared effect returns

A reconstructable stem set needs each audible path exactly once. Count dry subgroups and shared effects separately.

1. In the Mixer (**X**) route each family’s outputs to its own bus and aux. Put shared reverb on a separate send return. Keep every aux feeding the same stereo output.

2. Set a common cycle including decay time. Press **⌘B** and use identical start, end, format and sample rate for each pass. Turn off Normalize and automatic tail extension for equal lengths.

3. For each group, mute the other subgroup returns and the shared reverb return. Keep source channels feeding pre-return sidechains active so compressors still receive their keys.

![Separate passes to a common range](./assets/diagram.svg)

4. For the wet pass leave all sends feeding the reverb. Mute dry subgroup outputs downstream of those sends and print only the fully wet return.

5. Bypass nonlinear stereo-bus processing for a set meant to sum before mastering. A limiter reacts differently to isolated groups. Print the processed stereo mix separately.
