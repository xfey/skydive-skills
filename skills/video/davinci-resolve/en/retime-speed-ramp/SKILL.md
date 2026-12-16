---
name: davinci-resolve-retime-speed-ramp
title: "Retime Speed and Retime Frame curves with Optical Flow"
description: "Set speed points, read frame-curve slope, ease rate changes with Bézier handles and choose a frame interpolation process."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [Retime Speed, Bézier, Optical Flow, speed ramp]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Editor’s Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Editors-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 51 · Speed Effects"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "Casey Faris · Speed changes and slow motion"
    url: "https://www.youtube.com/watch?v=RTeA2Zr0IuE"
---

# Retime Speed and Retime Frame curves with Optical Flow

For a 50 fps clip on a 25 fps timeline, **50%** plays one source frame per timeline frame if the source still runs at 50 fps. The ramps may need interpolation.

1. On `Edit` (**Shift+4**) select the clip, press **T** for Trim Edit mode to ripple duration, then **Cmd+R** (Windows **Ctrl+R**) for `Retime Controls`. At both segment boundaries open the percentage menu → `Add Speed Point`.
2. Use the middle segment’s `Change Speed > 50%`. Leave the outside segments at **100%**. Drag the bottom of a speed point to move the boundary. Its top changes the speed to its left.

![Two speed points split normal speed from a half-speed hold](./assets/points.svg)

3. Open `Keyframes` and switch to the curve view. In `Parameters > Video` isolate `Retime Speed`. The height of each plateau represents speed. `Retime Frame` plots source position. A horizontal line freezes, a steeper incline speeds up and a falling line reverses playback.
4. Select both points, click `Ease In and Out` and pull the Bézier handles apart for longer ramps. A flat Speed plateau holds a constant rate. Press **A** to return to Selection mode.
5. In `Inspector > Retime and Scaling` choose `Retime Process > Optical Flow`, `Motion Estimation > Enhanced Better`. If crossing edges warp, compare `Nearest` at the original cadence.

![Bézier handles ease the transitions while a plateau preserves the action](./assets/curve.svg)
