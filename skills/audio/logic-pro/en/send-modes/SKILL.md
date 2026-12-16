---
name: logic-pro-send-modes
title: "Mixer send positions and independent pan"
description: "Tap a channel before or after its fader and build an independent cue mix with Sends on Faders."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Sends", "Pre Fader", "Post Pan", "Sends on Faders"]
sources:
  - title: "Apple · Logic Pro · Route audio via send effects"
    url: "https://support.apple.com/guide/logicpro/route-audio-via-send-effects-lgcp8ea0091c/mac"
  - title: "Apple · Logic Pro · Adjust panning for sends independently"
    url: "https://support.apple.com/guide/logicpro/adjust-panning-for-sends-independently-lgcp434ffa19/mac"
---

# Mixer send positions and independent pan

A send branches the channel signal to a bus. Its position determines whether volume and pan moves reach the destination.

1. Press **X** and choose `Sends > Bus` on a channel strip. Select an unused bus for a new aux and turn up the send knob. Reopen the slot menu to choose the tap.

2. `Pre Fader` takes signal before volume and pan. Its blue knob sits to the left of the slot. Use it for a headphone mix independent of main fader rides.

3. `Post Fader` follows the channel fader but precedes pan. `Post Pan` follows both and has a green ring.

![Three send positions](./assets/diagram.svg)

4. Select `Independent Pan` in the send menu to position the send separately. `Copy Pan to Send` initializes it from the channel’s current pan.

5. Choose `Sends on Faders` for the cue bus. The Mixer faders now set sends to that bus. Exit the mode to resume main level control.
