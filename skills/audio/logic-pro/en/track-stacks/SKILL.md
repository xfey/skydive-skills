---
name: logic-pro-track-stacks
title: "Folder and summing Track Stacks"
description: "Choose between VCA control and a shared audio path, then layer software instruments from the main track."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Track Stack", "Folder Stack", "Summing Stack", "VCA"]
sources:
  - title: "Apple · Logic Pro · Track stacks overview"
    url: "https://support.apple.com/guide/logicpro/track-stacks-overview-lgcp9bc4b63d/mac"
  - title: "Apple · Logic Pro · Create and edit track stacks"
    url: "https://support.apple.com/guide/logicpro/create-and-edit-track-stacks-lgcp5bafa811/mac"
---

# Folder and summing Track Stacks

Both stack types collapse subtracks under a main track. Only the summing stack creates a shared audio subgroup.

1. Select track headers, press **⇧⌘D** (`Track > Create Track Stack`), choose the stack type and click `Create`.

2. `Folder Stack` keeps the existing outputs. Its main VCA controls relative level, mute and solo across the subtracks.

3. `Summing Stack` routes outputs to a bus feeding the main aux. Insert a compressor there to react to the sum.

![Folder VCA and summing bus](./assets/diagram.svg)

4. Play or record MIDI on a summing main track to address all software instrument subtracks. Put a region on one subtrack for an independent part.

5. Changing a subtrack output to Stereo Out bypasses the summing aux even if the header remains nested. A send can feed a second destination in parallel.
