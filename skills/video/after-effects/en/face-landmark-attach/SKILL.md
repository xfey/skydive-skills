---
name: after-effects-face-landmark-attach
title: "Face Tracking landmarks and layer-space conversion"
description: "Select detailed feature tracking and convert animated points to composition coordinates with toComp()."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Face Tracking", "Face Track Points", "toComp", "expressions"]
sources:
  - title: "Face Tracking in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/track-faces/facetracking.html"
  - title: "Expression language in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-expressions/expression-language-reference/expression-language-reference.html"
---

# Face Tracking landmarks and layer-space conversion

**Face Tracking (Outline Only)** generates mask path keys. **Face Tracking (Detailed Features)** also supplies animated effect points in the footage layer’s local coordinates.

1. Rename the 2D footage `Face`. Start on a well-lit frontal frame and draw a loose elliptical mask around one face. Set mask mode to **None**.

2. Select the mask. Open `Window > Tracker`, choose **Method > Face Tracking (Detailed Features)** and analyze a few frames. Track forward and backward from the reference.

![Landmark → composition · Face mask · Feature point · Overlay](./assets/diagram.svg)

3. Press **E** on Face and expand **Face Track Points**. Select the feature point to reference. Use an unparented 2D target layer so that its **Position** is in composition space.

4. **Option-click** (Windows **Alt-click**) the target’s **Position** stopwatch and drag the expression pick whip to the feature point. Wrap the generated point reference in `thisComp.layer("Face").toComp( )`.

5. Append ` + [0,-12]` for a 12 px upward offset. The conversion follows footage scale and position. A single point supplies translation only.
