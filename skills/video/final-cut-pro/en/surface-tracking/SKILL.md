---
name: final-cut-pro-surface-tracking
title: "MotionVFX surface tracking and corner pinning"
description: "Attach a replacement layer to a moving plane with perspective changes."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "13+"
category: video
lang: en
os: [macos]
tags: ["mTracker Surface", "Corner Pin", "MotionVFX"]
sources:
  - title: "Apple · Use mTracker Surface"
    url: "https://support.apple.com/guide/final-cut-pro/use-mtracker-surface-ver478943837/mac"
  - title: "Apple · mTracker Surface controls"
    url: "https://support.apple.com/guide/final-cut-pro/mtracker-surface-controls-vera0c23ead3/mac"
  - title: "Apple · Browse and download MotionVFX effects"
    url: "https://support.apple.com/guide/final-cut-pro/browse-and-download-motionvfx-effects-ver6962d0413/mac"
---

# MotionVFX surface tracking and corner pinning

Final Cut Pro 13 integrates MotionVFX tools through Apple Creator Studio. mTracker Surface solves a plane using a defined region.

1. Open the MotionVFX browser (**⌥⇧5**). Download mTracker Surface under Tools and drag it onto the shot. Draw the region with Bezier in the viewer.

2. Choose Tracking Mode and use Tracker to track forward or backward. For manual correction use one point for position, two for rotation as well or four for perspective.

![Match the four corners · Replacement / Tracked plane](./assets/diagram.svg)

3. In the Video inspector click the drop zone, select replacement media in the browser and click Apply Clip. Open Image Distortion and match all four Corner Pin handles.

4. Enable Stabilization to lock the inspection view to the surface. This preview leaves the rendered movement intact. Turn it off to judge the moving composite.
