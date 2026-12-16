---
name: final-cut-pro-video-animation
title: "Video Animation curves and keyframe timing"
description: "Move keyframes in time and reshape how values change between them."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Video Animation", "keyframe", "easing"]
sources:
  - title: "Apple · Add video effect keyframes"
    url: "https://support.apple.com/guide/final-cut-pro/add-video-effect-keyframes-ver8e3f20ea/mac"
  - title: "Apple · Modify groups of keyframes"
    url: "https://support.apple.com/guide/final-cut-pro/modify-groups-of-keyframes-veraca9b445e/mac"
  - title: "Apple · Adjust effect curves"
    url: "https://support.apple.com/guide/final-cut-pro/adjust-effect-curves-ver8e3f1f04/mac"
---

# Video Animation curves and keyframe timing

The inspector sets precise values. Video Animation places those changes against clip time.

1. With the clip selected open the Video inspector (**⌘4**). Click the diamond beside a parameter. Move the playhead and change its value for the next keyframe.

2. Use `Clip > Show Video Animation` (**⌃V**). Expand a parameter such as Opacity. **⌥-click** the line to add points.

![Equal time and equal endpoints · Linear / Ease Both](./assets/diagram.svg)

3. Drag a point horizontally for timing and vertically for value. **⌘-drag** a point vertically for finer adjustment. A collapsed lane allows timing edits only.

4. **⌘-drag** the line between two points to bend it, or **⌃-click** the segment and choose a curve. Linear changes at constant rate. Ease Both slows at both ends.
