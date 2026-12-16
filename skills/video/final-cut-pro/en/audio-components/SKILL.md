---
name: final-cut-pro-audio-components
title: "Stereo, dual mono and audio components"
description: "Split independent microphones into components and trim them without detaching."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Audio Configuration", "Dual Mono", "components"]
sources:
  - title: "Apple · Configure audio channels"
    url: "https://support.apple.com/guide/final-cut-pro/configure-audio-channels-verc1fab5f6/mac"
  - title: "Apple · Multichannel audio editing examples"
    url: "https://support.apple.com/guide/final-cut-pro/multichannel-audio-editing-examples-verdcd16ec/mac"
  - title: "Apple · Monitor mono or dual mono audio"
    url: "https://support.apple.com/guide/final-cut-pro/monitor-mono-or-dual-mono-audio-verb5fd2aecd/mac"
---

# Stereo, dual mono and audio components

Stereo links a left and right pair. Dual mono exposes two channels for independent selection and mixing.

1. Select a browser source before editing or a timeline instance for a local change. Open `Audio inspector > Audio Configuration > Channels`.

2. Choose Dual Mono for two independent microphones. Keep Stereo for an actual stereo field. Configure channels before detailed component edits as reconfiguration can reset them.

![Two recorded channels · Stereo · linked / Dual Mono · separate](./assets/diagram.svg)

3. Skim each waveform and clear the checkbox for an empty or noisy input. Assign different subroles from each component’s Role menu.

4. Press **⌃⌥S** to expand audio components in the timeline. Trim one component edge or change its level. Collapse with the same shortcut.
