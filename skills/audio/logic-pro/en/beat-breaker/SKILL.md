---
name: logic-pro-beat-breaker
title: "Beat Breaker slice timing and repeats"
description: "Remap the input beat of a slice, reverse its playback or repeat it inside a fixed pattern."
app: logic-pro
app_name: "Logic Pro"
app_version: "11.2–13"
category: audio
lang: en
os: [macos]
tags: ["Beat Breaker", "Input Beat", "Repeat", "Speed"]
sources:
  - title: "Apple · Logic Pro · Beat Breaker overview"
    url: "https://support.apple.com/guide/logicpro/beat-breaker-overview-lgcpd8d5d067/mac"
  - title: "Apple · Logic Pro · Time mode"
    url: "https://support.apple.com/guide/logicpro/time-mode-lgcp1e1f7c86/mac"
  - title: "Apple · Logic Pro · Work with slices"
    url: "https://support.apple.com/guide/logicpro/work-with-slices-lgcpae2704b6/mac"
  - title: "Apple · Logic Pro · What’s new in Logic Pro 12"
    url: "https://support.apple.com/guide/logicpro/whats-new-in-logic-pro-12-lgcp022a8b80/mac"
---

# Beat Breaker slice timing and repeats

Beat Breaker processes a rolling audio buffer. A slice occupies a fixed output interval even when you move its source beat.

1. Insert `Audio FX > Multi Effects > Beat Breaker` on a channel strip. Choose a Pattern button and set Length to the desired repeat period.

2. Click the Slice Editor strip above the waveform to add a marker. Drag it horizontally to resize neighboring slices. Double-click its handle to remove the boundary.

3. In `Time` mode drag a slice vertically to change Input Beat and horizontally to change Speed. At −100% that slice plays backward at normal speed.

![Source beats inside fixed slices](./assets/diagram.svg)

4. Hold **⌘** and drag vertically for Curve to vary speed within the slice. In `Repeat` mode set up to eight repeats per slice.

5. Increase `De-click` to smooth discontinuities at cuts. In 12.3 and later, use Cutoff, Resonance and Pan modes for separate per-slice filtering and positioning.
