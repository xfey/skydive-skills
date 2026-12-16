---
name: after-effects-stabilize-motion-lock
title: "Stabilize Motion with one or two tracking points"
description: "Apply inverse tracking to the source layer and reframe with the remaining transform controls."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Stabilize Motion", "anchor point", "two-point tracking", "lock-on"]
sources:
  - title: "Tracking and stabilization motion workflows in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/track-motion/tracking-stabilizing-motion-cs5.html"
  - title: "School of Motion • How to Stabilize Footage in After Effects"
    url: "https://schoolofmotion.com/blog/stabilize-footage-in-after-effects"
---

# Stabilize Motion with one or two tracking points

Track a fixed background feature to remove camera movement, or track a moving subject to hold that subject stationary. Stabilize Motion applies the compensation to the tracked layer itself.

1. Select the footage at a clear reference frame. In `Window > Tracker` click **Stabilize Motion** and enable **Position**.

2. In the Layer panel put the inner region around an unmistakable corner. Enable **Rotation** and place point two along a long rigid edge if the horizon also rolls.

![Inverse translation · Drift · Anchor follows · Subject fixed](./assets/diagram.svg)

3. Analyze forward, return to the reference frame and analyze backward. Correct jumps before applying. Keep the original layer as the stabilization target.

4. Click **Apply** and choose **X and Y**. Press **U**. Translation compensation appears as **Anchor Point** keys, with Rotation keys if enabled.

5. Use **Position (P)** to place the locked point. Scrub for exposed corners and increase **Scale (S)** just enough to cover them. If tracking Scale too, nest first and enlarge the outer layer.
