---
name: final-cut-pro-scene-removal
title: "Scene Removal Mask and clean reference frames"
description: "Remove a stationary background using an unobstructed frame from the same shot."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Scene Removal Mask", "Reference", "composite"]
sources:
  - title: "Apple · Use the Scene Removal Mask"
    url: "https://support.apple.com/guide/final-cut-pro/use-the-scene-removal-mask-ver8f4ab60c6/mac"
  - title: "Apple · Use alpha channels"
    url: "https://support.apple.com/guide/final-cut-pro/use-alpha-channels-ver52cf382e/mac"
---

# Scene Removal Mask and clean reference frames

Changes in framing, lighting or background motion become false foreground detail.

1. Keep a clean background frame at the head or tail of a locked shot. Trim to place that frame at a reference position before applying the effect.

2. Search Effects (**⌘5**) for `Scene Removal Mask` and drag it onto the foreground. Open the Video inspector.

![Background subtraction · Reference / Foreground / Composite](./assets/diagram.svg)

3. In `Reference` choose First Frame or Last Frame. The one-second inset options bypass motion from starting or stopping the recording.

4. Layer the replacement below the masked clip. Insert a title between them to let the retained foreground occlude it. A reference containing the subject causes holes.
