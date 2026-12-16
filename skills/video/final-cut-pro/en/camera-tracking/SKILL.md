---
name: final-cut-pro-camera-tracking
title: "MotionVFX 3D camera tracking and title anchors"
description: "Transfer solved camera movement to a compatible 3D title."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "13+"
category: video
lang: en
os: [macos]
tags: ["mTracker 3D", "Copy Track", "MotionVFX"]
sources:
  - title: "Apple · mTracker 3D"
    url: "https://support.apple.com/guide/final-cut-pro/mtracker-3d-ver0d7876975/mac"
  - title: "Apple · Browse and download MotionVFX effects"
    url: "https://support.apple.com/guide/final-cut-pro/browse-and-download-motionvfx-effects-ver6962d0413/mac"
  - title: "Apple · Intro to MotionVFX"
    url: "https://support.apple.com/guide/final-cut-pro/intro-to-motionvfx-ver2e682ec27/mac"
---

# MotionVFX 3D camera tracking and title anchors

In Final Cut Pro 13 the integrated MotionVFX browser requires Apple Creator Studio. Camera translation supplies depth cues for a free camera solve.

1. Open MotionVFX (**⌥⇧5**), download mTracker 3D under Tools and drag it onto a continuous shot.

2. In `Video inspector > mTracker 3D > Movement` choose Free for translation plus rotation. Choose Tripod for rotation from a fixed position.

![Move tracking data to the title · Track / Copy Track / Paste Track / Anchor](./assets/diagram.svg)

3. Click Track, then Copy Track. Connect a compatible element from the mTracker 3D titles over the shot at the required start.

4. Select the added title, click Paste Track in its inspector, activate the viewer crosshairs and click the desired anchor point in the scene.
