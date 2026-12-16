---
name: logic-pro-drum-machine-designer
title: "Drum Machine Designer pad routing and choke groups"
description: "Layer pad sounds, remap trigger notes, mute overlapping decays and split patterns by kit piece."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Drum Machine Designer", "Pad", "Exclusive Group", "DMD"]
sources:
  - title: "Apple · Logic Pro · Use pad controls"
    url: "https://support.apple.com/guide/logicpro/use-pad-controls-lgcpdcdd1d7a/mac"
  - title: "Apple · Logic Pro · Use Step Sequencer with Drum Machine Designer"
    url: "https://support.apple.com/guide/logicpro/use-step-sequencer-with-drum-machine-designer-lgcp38edb881/mac"
---

# Drum Machine Designer pad routing and choke groups

The main track translates a pad’s input note into its output note. Playing a subtrack directly bypasses that translation.

1. Load `Drum Machine Designer` on an instrument track. Drag a sample to an empty pad and select it to expose `Q-Sampler Main` below.

2. Use the pad’s `Input` menu to assign or learn its trigger. Use `Output` to select the note sent to the subtrack instrument, for example C1 in and G2 out.

3. Assign the same input note to two pads to layer sounds. Expand the stack to set gain, pan and inserts separately on each subtrack.

![One input triggers two pads](./assets/diagram.svg)

4. Assign open and closed hi-hat pads to the same `Exclusive Group`. Triggering either cuts off the other pad’s ringing tail.

5. Control-click a pattern region and choose `Convert > Separate Pattern Region by Kit Piece`. Each row becomes a one-row region on its corresponding subtrack.
