---
name: after-effects-point-track-attach
title: "Point tracking — regions, attach points and motion targets"
description: "Configure one or two trackers and transfer translation, rotation or scale to a target layer."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Track Motion", "point tracker", "Attach Point", "null"]
sources:
  - title: "Tracking and stabilization motion workflows in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/track-motion/tracking-stabilizing-motion-cs5.html"
---

# Point tracking — regions, attach points and motion targets

One point supplies translation. A second point supplies the change in angle and distance used for rotation and scale.

1. Select the footage, open `Window > Tracker` and click **Track Motion**. Choose **Transform** for the track type. Enable **Position** and add **Rotation** or **Scale** as needed.

2. In the **Layer** panel fit the inner box tightly around a distinct corner. Allow just enough space in the outer box for the biggest jump between adjacent frames.

![Tracker regions · Feature · Search · Attach point](./assets/diagram.svg)

3. Drag the **Attach Point** crosshair to set a target offset independently of the feature region. For two-point tracking, separate the trackers on the same rigid plane to reduce angular jitter.

4. Click **Analyze Forward**. At the first slip return to the last accurate frame, resize the search region and step with **Analyze 1 Frame Forward** before resuming.

5. Click **Edit Target**, select the destination layer and click **Apply**. Choose **X and Y** or a single axis. For multiple destinations, apply to a null and parent the layers to it.
