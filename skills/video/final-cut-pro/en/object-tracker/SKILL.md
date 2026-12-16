---
name: final-cut-pro-object-tracker
title: "Object Tracker analysis and overlay offsets"
description: "Attach an effect or overlay to motion and offset it without moving the tracked region."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Object Tracker", "Point Cloud", "Transform"]
sources:
  - title: "Apple · Track an effect to a moving object"
    url: "https://support.apple.com/guide/final-cut-pro/track-an-effect-to-a-moving-object-ver02684fa6a/mac"
  - title: "Apple · Track an image or other clip to a moving object"
    url: "https://support.apple.com/guide/final-cut-pro/track-image-clip-a-moving-object-ver2a942843b/mac"
  - title: "Apple · Offset the position of a tracking effect"
    url: "https://support.apple.com/guide/final-cut-pro/offset-the-position-of-a-tracking-effect-ver53e581cac/mac"
  - title: "Apple · Change the tracking analysis method"
    url: "https://support.apple.com/guide/final-cut-pro/change-the-tracking-analysis-method-ver8d533c36e/mac"
---

# Object Tracker analysis and overlay offsets

A tracked effect receives a moving shape mask. A tracked title uses the movement to drive its transform.

1. Drag an effect from **⌘5** onto the target in the viewer. If a Magnetic Mask highlight appears, hold **⌘** while dragging to switch to a tracker.

2. For an overlay drag the title or image onto the object. Fit the tracking rectangle tightly around stable detail. Click `Analyze` or use a directional arrow.

![Keep the overlay offset constant · Reference frame / Later frame / Overlay](./assets/diagram.svg)

3. Select the overlay, press **⇧T** and choose `Transform` above the viewer to offset its position. In the Tracker menu disable Rotation or Scale when only position should follow.

4. In `Video inspector > Trackers > Analysis Method` use Machine Learning for recognized objects or Point Cloud for a textured plane. After changing methods reset the tracker and analyze again.
