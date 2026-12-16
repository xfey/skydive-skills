---
name: logic-pro-automation-modes
title: "Read, Touch, Latch, Write and automation offsets"
description: "Predict what happens on release and choose Trim or Relative to offset existing rides."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Touch", "Latch", "Write", "Trim", "Relative"]
sources:
  - title: "Apple · Logic Pro · Choose automation modes"
    url: "https://support.apple.com/guide/logicpro/choose-automation-modes-lgcpb1a6ab26/mac"
  - title: "Apple · Logic Pro · Record live automation"
    url: "https://support.apple.com/guide/logicpro/record-live-automation-lgcpb1a6c15d/mac"
---

# Read, Touch, Latch, Write and automation offsets

The automation mode determines when playback starts overwriting a curve and what happens when you let go.

1. Press **A** and open the track header’s Automation Mode menu. `Read` follows existing points. `Touch` writes while you move a control and returns to the old curve on release.

2. `Latch` begins writing on first movement and holds the last value after release until stopped. Use it for a sustained change.

3. `Write` overwrites enabled automation as the playhead passes, including untouched parameters. Switch to Read after a pass to play back the result.

![Fader release during playback](./assets/diagram.svg)

4. For Volume, Pan or Send levels choose Touch or Latch, reopen the menu and choose `Trim`. The centered control offsets the existing curve directly.

5. `Relative` works with Touch, Latch or Write. It writes a separate offset curve for those three parameter types. Edit it independently or consolidate it with the absolute curve.
