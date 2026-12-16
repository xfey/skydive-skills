---
name: ableton-live-clip-envelopes
title: "Clip modulation and unlinked envelopes"
description: "Combine relative modulation with absolute automation and give envelopes independent loop lengths."
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: en
os: [macos, windows]
tags: ["Clip Envelopes", "Modulation", "Unlinked"]
sources:
  - title: "Ableton · Live 12 · Clip Envelopes"
    url: "https://www.ableton.com/en/live-manual/12/clip-envelopes/"
  - title: "Ableton · Live 12 · Automation"
    url: "https://www.ableton.com/en/live-manual/12/automation/"
---

# Clip modulation and unlinked envelopes

Red automation sets an absolute value. Blue modulation varies the parameter relative to its current or automated setting.

1. Open `Envelopes` in Clip View. Use the device and control choosers to select a mixer or device parameter.

2. Session clips offer automation and modulation below the choosers. In Arrangement edit track automation in its lane and clip modulation in Clip View.

3. For track volume, a modulation dip reduces the level available at that moment. The same pattern under a fade produces progressively lower peaks.

![Volume over four clip cycles](./assets/diagram.svg)

4. `Linked` follows clip timing and Warp Marker edits. Switch to `Unlinked` to expose separate envelope start, end and loop controls.

5. Loop a three-bar envelope over a four-bar clip. With aligned starts their phases meet every **12 bars**. Disable envelope looping for a one-way sweep.
