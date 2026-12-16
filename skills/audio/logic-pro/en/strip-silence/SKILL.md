---
name: logic-pro-strip-silence
title: "Remove Silence thresholds and region edges"
description: "Split audio at sustained gaps and retain soft attacks and decay tails with adjustable margins."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Remove Silence", "Strip Silence", "Threshold"]
sources:
  - title: "Apple · Logic Pro · Remove silent passages"
    url: "https://support.apple.com/guide/logicpro/remove-silent-passages-lgcp86ee7672/mac"
  - title: "Apple · Logic Pro · Uses for Remove Silence"
    url: "https://support.apple.com/guide/logicpro/uses-for-remove-silence-lgcp5e08f225/mac"
---

# Remove Silence thresholds and region edges

Remove Silence creates regions referencing the original audio. Its preview outlines the passages that survive.

1. Select an audio region and press **⌃X**, or Control-click it and choose `Split > Remove Silence from Audio Region`.

2. Raise `Threshold` above the background level. A higher threshold can split quiet notes into multiple regions.

3. Increase `Minimum Time to accept as Silence` to ignore short dips below threshold. Decrease it to separate closely spaced hits.

![Threshold and retained margins](./assets/diagram.svg)

4. `Pre Attack-Time` backs up the start. `Post Release-Time` extends the end as far as the next start. Neither shifts the region anchor.

5. Enable `Search Zero Crossings` to move cuts to nearby zero crossings, then click `OK`. Gaps remain at their original timeline positions.
