---
name: final-cut-pro-white-balance-match
title: "Manual white balance and shot matching"
description: "Neutralize a cast or transfer the appearance of a reference frame."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Balance Color", "Match Color", "Comparison Viewer"]
sources:
  - title: "Apple · Manually white-balance clips"
    url: "https://support.apple.com/guide/final-cut-pro/manually-white-balance-clips-ver691a72df7/mac"
  - title: "Apple · Match color between clips in the timeline"
    url: "https://support.apple.com/guide/final-cut-pro/match-color-between-clips-in-the-timeline-verbbd35b3e/mac"
  - title: "Apple · Compare two video frames"
    url: "https://support.apple.com/guide/final-cut-pro/compare-two-video-frames-ver881dea3ac/mac"
---

# Manual white balance and shot matching

White Balance samples a surface in the target shot. Match Color uses a complete reference image.

1. Park on a representative frame. Choose `Modify > Balance Color` (**⌥⌘B**). Open the Video inspector with **⌘4**.

2. Under `Balance Color` choose `White Balance`. With the eyedropper click or drag over a well-exposed neutral white area. Avoid clipped reflections.

![Neutral sample versus full frame · White Balance / Match Color / Sample / Reference](./assets/diagram.svg)

3. For shot matching select the destination clip and press **⌥⌘M**. Skim to a reference frame in the browser or timeline and click to sample it.

4. Try another reference before clicking `Apply Match`. A frame dominated by a single color can transfer that bias.

5. Toggle the correction in the Video inspector. Open Comparison Viewer with **⌃⌘6** to compare frames alongside the RGB traces.
