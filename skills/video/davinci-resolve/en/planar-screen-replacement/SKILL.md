---
name: davinci-resolve-planar-screen-replacement
title: "Planar Tracker perspective solve, occlusion mask and Corner Pin"
description: "Track rigid texture, exclude occlusions from analysis and pin a second image to four independent corners in Fusion."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [Fusion, Planar Tracker, Corner Pin, screen replacement]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Visual Effects Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Fusion-Visual-Effects.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 119 · Tracking Nodes"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "Casey Faris · Dead Simple Guide to the Planar Tracker in Fusion"
    url: "https://www.youtube.com/watch?v=F-Pr1GGmyVU"
---

# Planar Tracker perspective solve, occlusion mask and Corner Pin

The tracking polygon selects texture for the motion solve. Corner Pin defines where the insert lands at reference time. Match the insert to the plane’s undistorted aspect ratio.

1. Open the shot in `Fusion` (**Shift+5**). Select `MediaIn1`, press **Shift+Space**, add `Planar Tracker` and press **1**. Find a sharp frame with all corners visible. Click `Reference Time > Set`.
2. In `Track` mode select `Motion Type > Perspective`. Draw around fixed coplanar detail. Exclude reflections and changing detail. For a moving obstruction, animate a Polygon into the white `Occlusion Mask` input.
3. Click `Track to End`, `Go`, then `Track to Start`. Preview `Steady`. If the texture slides, redraw the pattern and retrack before positioning the insert.

![Track the textured bezel and pin to the inner corners](./assets/plane.svg)

4. Return to the reference frame and set `Operation Mode > Corner Pin`. Drag the new clip from `Media Pool` into empty node space. Connect `MediaIn2` to green `Corner Pin 1`. Set `Merge Mode > FG over BG`.
5. Drag all four pins to the target corners. The white mask only excludes tracking data. To restore an occluding object, merge the original above the result with an animated foreground mask on the Merge’s blue input.

![Original to orange, screen insert to green and output to MediaOut](./assets/pin.svg)

![Illustrated screen replacement before and after corner pinning](./assets/insert.png)
